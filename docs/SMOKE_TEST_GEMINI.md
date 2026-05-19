# Gemini Provider Smoke Test — Secure Runbook

Purpose
- Provide a minimal, repeatable procedure to run a single-record smoke test for the Gemini provider via the Defog `chat_async` path and the `sql-eval` smoke harness.

Files created during testing
- Sample JSON: /tmp/gemini_single_record_test.json
- Sample DB: /tmp/gemini_single_record_test.db
- Repo smoke harness: sql-eval/smoke_test.py
- GeminI provider patched (runtime): .venv/lib/python3.11/site-packages/defog/llm/providers/gemini_provider.py

Prerequisites
- Use the repository Python virtual environment: `source .venv/bin/activate` or run using `./.venv/bin/python`.
- Install dependencies into `.venv` (if not already installed). Prefer using the repo-provided venv.
- Place API keys in a local `.env` (DO NOT commit this file): set `GEMINI_API_KEY` in `.env` or in environment.

Important security guidance
- Never paste or commit `GEMINI_API_KEY` or any other secrets into the repository, issues, or public chat. Keep keys in a local `.env` file or use your OS keyring/secret manager.
- Add `.env` to `.gitignore` (the repo already has a `.env` file locally; ensure it is not committed for public repos).
- If you need CI runs, inject the key from your CI provider's secrets store rather than committing it.

Quick create-sample steps (local, ephemeral)
1. Create the SQLite DB and sample JSON (runs locally, no secrets required):

```bash
python3.11 - <<'PY'
import sqlite3, json, os
sample_db='/tmp/gemini_single_record_test.db'
if os.path.exists(sample_db):
    os.remove(sample_db)
conn=sqlite3.connect(sample_db)
conn.execute('CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT, age INTEGER);')
conn.executemany('INSERT INTO users (name, age) VALUES (?, ?)', [('Alice',30),('Bob',19),('Carol',25)])
conn.commit(); conn.close()
sample=[{
  'schema':'CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT, age INTEGER);',
  'question':'List the names of users older than 20.',
  'query':'SELECT name FROM users WHERE age > 20 ORDER BY name;',
  'db_path': sample_db,
}]
with open('/tmp/gemini_single_record_test.json','w',encoding='utf-8') as f:
    json.dump(sample,f)
print('created /tmp/gemini_single_record_test.json and db')
PY
```

Run commands
- Use the repo venv to run the smoke harness (reads `.env` automatically via `dotenv`):

```bash
# from repo root
source .venv/bin/activate
./.venv/bin/python sql-eval/smoke_test.py --sample-file /tmp/gemini_single_record_test.json --num-questions 1 --models gemini-2.5-flash
```

- Alternatively, invoke the Defog provider path directly (programmatic test):

```python
# run from repo root using repo venv
from dotenv import load_dotenv
load_dotenv()
from defog.llm.utils import chat_async
import asyncio
messages=[{'role':'user','content':'Write a SQL query to list the names of users older than 20.'}]
response = asyncio.run(chat_async(provider='gemini', model='gemini-2.5-flash', messages=messages))
print(response.content)
```

What to expect
- The patched provider sends Gemini Interactions-style `input` (step lists) rather than older role/turn lists.
- Example returned content will include an SQL query (often inside a code block). Use `normalize_sql()` or strip markdown to extract the SQL.
- The test run prints latency, tokens used and cost if the provider returns usage fields.

Troubleshooting notes
- If you see `ModuleNotFoundError: No module named 'pandas'`, run tests with the repo `.venv` python or install missing packages into `.venv`.
- If Gemini client raises an interaction shape mismatch, ensure `google-genai` is the supported version used by this workspace and the provider code supports `steps` and `output_text` (the local `.venv` copy was patched during development).

Audit & change history
- Keep this file as the single-source-of-truth for running the single-record smoke test.
- If provider code is patched in `.venv`, prefer applying the fix into the upstream `defog` package in source control and then reinstalling into the venv to avoid local drift.

Appendix: Useful file references
- Smoke harness: sql-eval/smoke_test.py
- Defog provider (runtime): .venv/lib/python3.11/site-packages/defog/llm/providers/gemini_provider.py

Last updated: 2026-05-19
