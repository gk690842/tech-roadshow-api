File "/Users/gauravkumar/ufd-agent/dashboard.py", line 537, in <module>
    checks = checklist.run(post)
             ^^^^^^^^^^^^^^^^^^^
File "/Users/gauravkumar/ufd-agent/agent/checklist.py", line 25, in run
    out.append((f >= 0.3 or None, f"Matches the source (score {f})" if f >= 0.3 else f"Low match with source ({f}) — compare first"))
                ^^^^^^^^
