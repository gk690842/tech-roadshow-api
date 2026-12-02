"""Pre-post quality checklist. Returns list of (ok: True/False/None(=tip), message)."""
from . import writer, pipeline


def _num(x):
    """Old/fallback drafts may store the match score as '' or text -> treat as unknown."""
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def run(post):
    cap = writer.full_caption(post)
    tags = post.get("hashtags", [])
    imgs = pipeline.images_for_post(post)
    s0 = (post.get("slides") or [{}])[0]
    out = [
        (bool(imgs), f"{len(imgs)} image(s) will be posted" if imgs else "No slides included / rendered — click 💾 Save & render"),
        (len(cap) <= 2200, f"Caption length {len(cap)}/2200"),
        (len(tags) <= 30, f"{len(tags)}/30 hashtags"),
        (bool(s0.get("headline") or s0.get("top_text") or s0.get("layers")), "Main slide has a headline"),
        (bool(s0.get("bg_path") or (s0.get("photos") or [""])[0]) or None,
         "Main slide has a photo" if s0.get("bg_path") else "Main slide has no photo (OK, but photos usually get more reach)"),
        (len(post.get("caption", "")) >= 150 or None, "Caption gives full context" if len(post.get("caption", "")) >= 150
         else "Caption is short — add more context?"),
    ]
    has_ctx = any(s.get("template") == "context" and s.get("include", True) for s in post.get("slides", []))
    if s0.get("template") in ("news", "fact"):
        out.append((has_ctx or None, "Full-story slide included" if has_ctx else "No 'Full story' slide in the post"))
    f = _num(post.get("faithful"))
    if f is not None:
        out.append((f >= 0.3 or None, f"Matches the source (score {f})" if f >= 0.3 else f"Low match with source ({f}) — compare first"))
    if post.get("verify"):
        out.append((None, f"{len(post['verify'])} thing(s) to check — see the yellow notes above"))
    return out
