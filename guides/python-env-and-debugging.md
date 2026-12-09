# Python Virtual Environments, `.env` and Debugging

Everything you need to manage Python packages cleanly, keep API keys out of code, and debug errors calmly.

---

## 1. Virtual environments (`.venv`)

A **virtual environment** is a private copy of Python and installed packages inside your project folder. It stops packages from one project breaking another.

### Create it once per project

```sh
cd ai-sql
python3 -m venv .venv
```

### Activate it EVERY time you open a new Terminal

```sh
source .venv/bin/activate
```

When it is active, your prompt starts with `(.venv)`. Inside an active `.venv`, use `python` and `pip` (they point to Python 3.12 inside `.venv`).

> **Common trap:** Opening a **new Terminal window** automatically deactivates `.venv`. If `python` says `command not found` or `ModuleNotFoundError`, check whether `(.venv)` is in your prompt and run `source .venv/bin/activate` again.

### Installing packages and `requirements.txt`

```sh
pip install anthropic openai python-dotenv
pip install "psycopg[binary]"   # Quotes are required on macOS zsh!
```

Keep a `requirements.txt` file in your project root listing only the packages your project imports directly, one per line:

```text
streamlit
anthropic
elevenlabs
psycopg[binary]
python-dotenv
```

Someone else (or Streamlit Community Cloud) can then install the exact same stack with `pip install -r requirements.txt`.

---

## 2. Keeping secrets in `.env` (better than hardcoding)

Putting keys in a project-local `.env` file (listed in `.gitignore`!) is cleaner than leaving database passwords permanently in `~/.zshrc`, and it matches how real teams work.

1. Install once: `pip install python-dotenv`
2. Create a file named `.env` in your project folder (and make sure `.env` is in `.gitignore`):
   ```env
   ANTHROPIC_API_KEY=sk-ant-...
   OPENAI_API_KEY=sk-...
   ELEVENLABS_API_KEY=...
   DATABASE_URL=postgresql://...
   ```
3. Load it at the top of your Python script:
   ```python
   from dotenv import load_dotenv
   load_dotenv()  # loads keys from .env into os.environ (does nothing if .env is absent)
   ```
   The `anthropic`, `openai`, and `elevenlabs` Python clients automatically read `ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, and `ELEVENLABS_API_KEY` from the environment once `load_dotenv()` has run.
4. Commit a template named `.env.example` (with fake placeholder values, never real keys) so anyone reading your repo knows which variables are required.

### How this works on Streamlit Community Cloud (Week 8)

- Locally, `load_dotenv()` reads your `.env` file (or you can put local Streamlit secrets in `.streamlit/secrets.toml`, also in `.gitignore`).
- On **Streamlit Community Cloud**, paste the same `KEY = "value"` pairs into **App settings → Secrets**. Top-level secrets are exposed in both `st.secrets["KEY"]` and `os.environ["KEY"]`, so a helper like `os.getenv("DATABASE_URL") or st.secrets.get("DATABASE_URL")` works both locally and online.

---

## 3. Reading Python errors (tracebacks)

When Python crashes, it prints a **traceback** — a stack of function calls. **Always read it from the bottom line up:**

```text
Traceback (most recent call last):
  File "/Users/you/ai-sql/text_to_sql.py", line 18, in <module>
    ask("Which 5 customers spent the most?")
  File "/Users/you/ai-sql/text_to_sql.py", line 15, in ask
    print(db.execute(sql).fetchall())
sqlite3.OperationalError: no such table: customers
```

1. **Bottom line:** The exact error (`sqlite3.OperationalError: no such table: customers`).
2. **Lines just above it (in YOUR file, not inside `.venv/`):** The exact file and line number (`text_to_sql.py`, line 15).

### Common beginner errors decoded

| Error | Usual cause | Quick fix |
| --- | --- | --- |
| `ModuleNotFoundError: No module named 'anthropic'` | `.venv` is not active, or VS Code is using system Python | Run `source .venv/bin/activate` or select `.venv` in VS Code |
| `FileNotFoundError` or empty SQLite schema | Terminal is in the wrong folder, or filename case differs | Check `pwd` and `ls`; open SQLite with `sqlite3.connect("file:chinook.db?mode=ro", uri=True)` |
| `AuthenticationError` / missing API key | `.env` not loaded, typo in variable name, or `~/.zshrc` not reloaded | Check `load_dotenv()` and print `bool(os.getenv("ANTHROPIC_API_KEY"))` (never print the key itself) |
| `ImportError: no pq wrapper available` | Installed `psycopg` instead of `psycopg[binary]` | Run `pip install "psycopg[binary]"` |
| `zsh: no matches found: psycopg[binary]` | Unquoted square brackets in macOS `zsh` | Wrap in quotes: `pip install "psycopg[binary]"` |

---

## 4. Catching errors with `try` / `except`

In Week 4 (looping over 20 test questions) and Week 7 (the web app), one invalid SQL query or temporary API timeout should **not** crash the entire program:

```python
try:
    rows = db.execute(sql).fetchall()
except Exception as err:
    print("Query failed:", err)
    rows = []
```

### Asking an AI assistant for debugging help

If you are stuck for more than 30 minutes:

1. Copy the **exact error message** (the full traceback).
2. Share only the **10–20 lines of code** around the failing line.
3. Ask: *"Explain why this error happens and what I should check — do not rewrite the whole script."*
4. **Never paste API keys, database passwords, or connection strings into any chat.**

Back to: [Guides index](README.md) · [Course home](../README.md)
