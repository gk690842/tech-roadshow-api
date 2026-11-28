"""Uploads media to Cloudflare R2 and publishes to Instagram: single, carousel (2-10), Reel, Story.
v3.1: auto-pause ONLY on real Meta rate-limit / spam blocks. Token or permission errors are shown
immediately and do NOT lock posting for 24 hours."""
import os, time, requests, boto3
from datetime import datetime, timezone, timedelta
from dotenv import load_dotenv
from . import db

load_dotenv()
E = os.getenv
# Meta error codes that mean "slow down" -> pause. Everything else (190 token, 10/200 permission, 100 bad
# parameter...) is a setup problem that must be fixed, so pausing would only hide it.
RATE_LIMIT_CODES = {4, 17, 32, 368, 613, 9, 2207042}


def limits_ok():
    load_dotenv(override=True)
    if E("IG_POSTING_ENABLED", "false").lower() != "true":
        return False, "Instagram posting is OFF (set IG_POSTING_ENABLED=true in .env)"
    if db.get_setting("paused") == "1":
        return False, "Posting paused from the dashboard"
    until = db.get_setting("blocked_until")
    if until and datetime.fromisoformat(until) > datetime.now(timezone.utc):
        return False, f"Auto-paused after a Meta rate limit until {until[:16]} UTC (Settings → clear)"
    cap = int(E("IG_DAILY_LIMIT", "3"))
    if db.posted_today() >= cap:
        return False, f"Daily limit reached ({cap}). Change IG_DAILY_LIMIT in .env"
    return True, "OK"


def upload_r2(path, content_type="image/jpeg"):
    s3 = boto3.client("s3", endpoint_url=f"https://{E('R2_ACCOUNT_ID')}.r2.cloudflarestorage.com",
                      aws_access_key_id=E("R2_ACCESS_KEY"), aws_secret_access_key=E("R2_SECRET_KEY"), region_name="auto")
    key = "posts/" + datetime.now().strftime("%Y%m%d_%H%M%S_") + os.path.basename(path)
    s3.upload_file(path, E("R2_BUCKET"), key, ExtraArgs={"ContentType": content_type})
    return f"{E('R2_PUBLIC_URL').rstrip('/')}/{key}"


def api(method, path, block=True, **data):
    load_dotenv(override=True)
    host = E("IG_GRAPH_HOST", "https://graph.facebook.com/v25.0")
    data["access_token"] = E("IG_ACCESS_TOKEN")
    if method == "post":
        r = requests.post(f"{host}/{path}", data=data, timeout=90)
    else:
        r = requests.get(f"{host}/{path}", params=data, timeout=60)
    j = r.json()
    if "error" in j:
        err = j["error"]
        code, msg = err.get("code"), err.get("message", str(j))
        if block and code in RATE_LIMIT_CODES:
            db.set_setting("blocked_until", (datetime.now(timezone.utc) + timedelta(hours=24)).isoformat())
            raise RuntimeError(f"Meta rate limit (code {code}) — posting paused 24h for safety: {msg}")
        hint = ""
        if code == 190:
            hint = " → Token expired/invalid: generate a new Page token (see setup steps)."
        elif code in (10, 200) or "permission" in msg.lower():
            hint = " → Token is missing a permission: regenerate it with the pages_* and instagram_* permissions."
        raise RuntimeError(f"Meta error {code}: {msg}{hint}")
    return j


def _wait(cid, tries=40, every=5):
    for _ in range(tries):
        s = api("get", cid, fields="status_code,status")
        if s.get("status_code") == "FINISHED":
            return
        if s.get("status_code") == "ERROR":
            raise RuntimeError(f"Instagram could not process the media: {s.get('status', '')}")
        time.sleep(every)
    raise RuntimeError("Instagram processing timed out")


def check_token():
    """Read-only check used by Settings → Test Instagram. Never pauses posting."""
    return api("get", E("IG_USER_ID"), block=False, fields="username,followers_count,media_count")


def publish(image_paths, caption):
    ok, why = limits_ok()
    if not ok:
        raise RuntimeError(why)
    check_token()   # fail fast on token/permission problems before uploading anything
    uid = E("IG_USER_ID")
    urls = [upload_r2(p) for p in image_paths[:10]]
    if len(urls) == 1:
        cid = api("post", f"{uid}/media", image_url=urls[0], caption=caption[:2200])["id"]
    else:
        kids = []
        for u in urls:
            k = api("post", f"{uid}/media", image_url=u, is_carousel_item="true")["id"]
            _wait(k)
            kids.append(k)
        cid = api("post", f"{uid}/media", media_type="CAROUSEL", children=",".join(kids), caption=caption[:2200])["id"]
    _wait(cid)
    return api("post", f"{uid}/media_publish", creation_id=cid)["id"]


def publish_reel(video_path, caption, share_to_feed=True):
    ok, why = limits_ok()
    if not ok:
        raise RuntimeError(why)
    check_token()
    uid = E("IG_USER_ID")
    url = upload_r2(video_path, "video/mp4")
    cid = api("post", f"{uid}/media", media_type="REELS", video_url=url, caption=caption[:2200],
              share_to_feed="true" if share_to_feed else "false")["id"]
    _wait(cid, tries=60, every=10)
    return api("post", f"{uid}/media_publish", creation_id=cid)["id"]


def publish_story(image_path):
    uid = E("IG_USER_ID")
    url = upload_r2(image_path)
    cid = api("post", f"{uid}/media", media_type="STORIES", image_url=url)["id"]
    _wait(cid)
    return api("post", f"{uid}/media_publish", creation_id=cid)["id"]


def permalink(media_id):
    try:
        return api("get", media_id, block=False, fields="permalink").get("permalink", "")
    except Exception:
        return ""
