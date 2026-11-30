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
