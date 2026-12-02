LONG=$(curl -s -G "https://graph.facebook.com/v25.0/oauth/access_token" --data-urlencode "grant_type=fb_exchange_token" --data-urlencode "client_id=$APP_ID" --data-urlencode "client_secret=$APP_SECRET" --data-urlencode "fb_exchange_token=$SHORT" | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('access_token') or d)")

curl -s -G "https://graph.facebook.com/v25.0/me/accounts" --data-urlencode "fields=name,access_token,instagram_business_account{id,username}" --data-urlencode "access_token=$LONG" | python3 -m json.tool

python -c "from agent import publisher; print(publisher.check_token())"

error

TypeError: '>=' not supported between instances of 'str' and 'float'
2026-11-30 16:09:38.389 Uncaught app execution
Traceback (most recent call last):
  File "/Users/gauravkumar/ufd-agent/venv/lib/python3.12/site-packages/streamlit/runtime/scriptrunner/exec_code.py", line 136, in exec_func_with_error_handling
    result = func()
             ^^^^^^
  File "/Users/gauravkumar/ufd-agent/venv/lib/python3.12/site-packages/streamlit/runtime/scriptrunner/script_runner.py", line 936, in code_to_exec
    exec(code, module.__dict__)  # noqa: S102
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/gauravkumar/ufd-agent/dashboard.py", line 504, in <module>
    checks = checklist.run(post)
             ^^^^^^^^^^^^^^^^^^^
  File "/Users/gauravkumar/ufd-agent/agent/checklist.py", line 24, in run
    out.append((f >= 0.3 or None, f"Matches the source (score {f:.2f})" if f >= 0.3 else f"Low match with source ({f:.2f}) — compare before posting"))
                ^^^^^^^^
TypeError: '>=' not supported between instances of 'str' and 'float'
2026-11-30 16:09:47.509 Uncaught app execution
Traceback (most recent call last):
  File "/Users/gauravkumar/ufd-agent/venv/lib/python3.12/site-packages/streamlit/runtime/scriptrunner/exec_code.py", line 136, in exec_func_with_error_handling
    result = func()
             ^^^^^^
  File "/Users/gauravkumar/ufd-agent/venv/lib/python3.12/site-packages/streamlit/runtime/scriptrunner/script_runner.py", line 936, in code_to_exec
    exec(code, module.__dict__)  # noqa: S102
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/gauravkumar/ufd-agent/dashboard.py", line 504, in <module>
    checks = checklist.run(post)
             ^^^^^^^^^^^^^^^^^^^
  File "/Users/gauravkumar/ufd-agent/agent/checklist.py", line 24, in run
    out.append((f >= 0.3 or None, f"Matches the source (score {f:.2f})" if f >= 0.3 else f"Low match with source ({f:.2f}) — compare before posting"))
                ^^^^^^^^
TypeError: '>=' not supported between instances of 'str' and 'float'

output of grep command
./run_agent.py:39:        if made >= DRAFTS_PER_RUN or s["score"] < MIN_SCORE:
./run_agent.py:52:            print(f"📝 Draft #{did}: {s['title'][:70]} (score {s['score']})")
./agent/checklist.py:24:        out.append((f >= 0.3 or None, f"Matches the source (score {f:.2f})" if f >= 0.3 else f"Low match with source ({f:.2f}) — compare before posting"))
./agent/db.py:18:        score REAL DEFAULT 0, drafted INTEGER DEFAULT 0);
./agent/collector.py:1:"""Monitors trending sources (RSS, Google Trends, YouTube) and scores stories."""
./agent/collector.py:63:def score(published, n):
./agent/collector.py:94:            c.execute("""INSERT INTO stories(key,title,summary,link,source,published,first_seen,sources,score)
./agent/collector.py:96:                      it["published"].isoformat(), db.now(), json.dumps([it["source"]]), score(it["published"], 1)))
./agent/collector.py:109:        r["score"] = score(datetime.fromisoformat(r["published"]), r["seen_count"])
./agent/collector.py:110:    rows.sort(key=lambda r: r["score"], reverse=True)
./agent/insights.py:26:            stats["score"] = stats.get("likes", 0) + 3 * stats.get("comments", 0) + 4 * stats.get("saved", 0) + 4 * stats.get("shares", 0)
./agent/insights.py:47:        if not ts or "score" not in st:
./agent/insights.py:50:        by_hour[t.hour].append(st["score"])
./agent/insights.py:51:        by_day[t.strftime("%A")].append(st["score"])
./dashboard.py:720:        x.metric("Score", s["score"])
./dashboard.py:806:                     "Reach": sst.get("reach"), "Saves": sst.get("saved"), "Shares": sst.get("shares"), "Score": sst.get("score"),
./dashboard.py:815:                st.write(f"**{r['Headline']}** — score {r['Score']} ({r['Likes']} likes, {r['Comments']} comments)")


cd ~/ufd-agent && source venv/bin/activate && python -c "import importlib; [print(('✅ ' if not (e:=None) else '')+m) if importlib.util.find_spec('agent.'+m) else print('❌ MISSING: agent/'+m+'.py') for m in ['db','envfile','llm','wiki','images','ocr','writer','renderer','publisher','notifier','exporter','checklist','telegram_bot','dupes','collector','link_import','prompt_post','pipeline','reels','insights','jobs']]"
