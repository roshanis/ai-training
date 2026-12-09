# Developer Basics Guides

Bundled cheat sheets for Terminal, VS Code, Markdown, Git/GitHub, AI tools & model costs, Python `.venv`/`.env`, debugging and Supabase/Postgres.

---

## Terminal, VS Code and Markdown

A quick survival guide for macOS Terminal (`zsh`), VS Code, and Markdown.

---

### 1. Everyday Mac Terminal commands

Open Terminal from **Applications → Utilities → Terminal** (or press `Cmd + Space`, type `Terminal`, press Enter).

| Command | What it does | Example |
| --- | --- | --- |
| `pwd` | Print the folder you are currently in | `pwd` |
| `ls` | List files in the current folder (`ls -la` shows hidden files like `.env` and `.gitignore`) | `ls -la` |
| `cd <folder>` | Move into a folder (`cd ..` goes up one level; `cd ~` goes home) | `cd ~/ai-sql` |
| `mkdir <name>` | Create a new folder | `mkdir ai-sql` |
| `cat <file>` | Print a short file in Terminal | `cat requirements.txt` |
| `clear` | Clear the screen | `clear` |

#### Four shortcuts that save time

- **Tab:** Autocompletes file and folder names so you do not have to type them in full.
- **Up arrow (`↑`):** Recalls your previous commands.
- **`Ctrl + C`:** Stops a running script or local web server (like `streamlit run app.py`).
- **Quotes for spaces or brackets:** On macOS `zsh`, wrap folder names with spaces or package extras with brackets in quotes — for example, `pip install "psycopg[binary]"`.

#### Editing hidden files (like `~/.zshrc` or `.env`)

Files starting with a dot (`.`) are hidden in Finder. You can open or create them from Terminal:

- In VS Code (easiest): `code ~/.zshrc` (if `code` is not found yet, open VS Code, press `Cmd + Shift + P`, and run **Shell Command: Install 'code' command in PATH**).
- In Terminal with `nano`: `nano ~/.zshrc` — type your edits, press `Ctrl + O` then Enter to save, and `Ctrl + X` to exit.
- After changing `~/.zshrc`, either open a **new Terminal window** or run `source ~/.zshrc`.

---

### 2. VS Code essentials

After installing [VS Code](https://code.visualstudio.com/):

1. **Install the Python extension:** Click the Extensions icon on the left sidebar (four squares), search for **Python** (by Microsoft), and click **Install**.
2. **Open a folder, not a single file:** Use **File → Open Folder** and pick your project folder (for example, `ai-sql`). That makes file paths like `chinook.db` and `.env` work reliably.
3. **Use the built-in Terminal:** Press ``Ctrl + ` `` (backtick, above Tab) or open **Terminal → New Terminal**. It automatically starts inside your open project folder.
4. **Select your `.venv` interpreter (critical from Week 4 onward):**
   - Press `Cmd + Shift + P`, type **Python: Select Interpreter**, and choose the one inside `.venv` (for example, `./.venv/bin/python`).
   - If you skip this, clicking the Play button in VS Code runs the system Python instead of `.venv` and fails with `ModuleNotFoundError`.

---

### 3. Markdown in 2 minutes

GitHub renders `.md` files (such as `README.md` in your learning journal and project repos) cleanly when you use a few simple symbols:

````markdown
## Main heading
### Sub-heading

**Bold text** and *italic text*.

- Bullet point one
- Bullet point two

A [link to Python](https://www.python.org/) and inline `code`.

```python
print("Hello, world!")
```

| Model | Score | Cost (₹/question) | Speed (s) |
| --- | --- | --- | --- |
| Claude | 18/20 | ₹0.12 | 1.4 |
| OpenAI | 17/20 | ₹0.09 | 1.1 |
````

---

## Git and GitHub Basics

Think of **Git** as a transaction log and snapshot system on your Mac — every commit is a named savepoint you can inspect or roll back to. **GitHub** is the remote copy where your code lives online and where employers can see your work.

---

### 1. One-time setup on your Mac

Run these once after `xcode-select --install` (replace with your name and the email on your GitHub account):

```sh
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
git config --global init.defaultBranch main
```

#### Signing in to GitHub from Terminal

GitHub no longer accepts your account password in Terminal when pushing code. Pick **one** of these easy methods:

- **Option A — VS Code (easiest if you already have VS Code):** Sign in to GitHub inside VS Code (Account icon in the bottom-left corner). When you clone or push from VS Code's Source Control panel or Terminal, VS Code handles login automatically.
- **Option B — GitHub CLI (`gh`):** Install from [cli.github.com](https://cli.github.com/) (or `brew install gh` if you have Homebrew), then run:
  ```sh
  gh auth login
  ```
  Choose **GitHub.com → HTTPS → Login with a web browser** and follow the prompt.

---

### 2. Create `.gitignore` BEFORE your first commit

Every Python project folder should have a `.gitignore` file **before** you run `git add`. Without it, you can accidentally commit `.venv/` (hundreds of megabytes — GitHub rejects files over 100 MB) or your `.env` secrets file.

Save this as `.gitignore` in the root of your project folder:

```gitignore
## Python virtual environment and cache
.venv/
__pycache__/
*.pyc

## Secrets — NEVER commit these
.env
.streamlit/secrets.toml

## Local macOS and large local files
.DS_Store
*.db
```

*(If you want `chinook.db` left out of GitHub because it is a public sample download, `*.db` keeps your repo small and clean. Add a note in your README showing where to download it.)*

---

### 3. Starting a repository

**If you created an empty repository on GitHub first (recommended):**

```sh
git clone https://github.com/<your-username>/<repo-name>.git
cd <repo-name>
```

**If you already created a local folder first:**

```sh
cd ai-sql
git init
git remote add origin https://github.com/<your-username>/ai-sql.git
```

---

### 4. The daily 6 commands

Run these inside your project folder whenever you reach a clean milestone (for example, before changing a prompt or refactoring your agent):

```sh
git status                   # 1. See which files changed or are untracked
git diff                     # 2. Review the exact lines you changed
git add text_to_sql.py       # 3. Stage specific files (safer than "git add .")
git status                   #    Double-check nothing secret or huge is staged!
git commit -m "Add OpenAI comparison to text_to_sql.py"  # 4. Save snapshot
git push -u origin main      # 5. Upload to GitHub (after the first time, just: git push)
```

Other handy commands:

- `git pull` — download changes you made on GitHub (for example, edits to your journal README in the browser).
- `git log --oneline -n 10` — see your last 10 savepoints.
- `git checkout -- <file>` — throw away unsaved edits to one file and go back to the last commit.

---

### 5. Secret safety checklist (run before every push)

Before pushing a project that uses API keys or database passwords:

1. Run `git status` — confirm `.env`, `.streamlit/secrets.toml`, and `.venv/` do **not** appear.
2. Run `git diff --staged` — scan for `sk-`, `postgres://`, or passwords.
3. **If a key or password ever gets pushed to GitHub:**
   - **Revoke / delete the key immediately** in the provider's Console (Claude, OpenAI, ElevenLabs, or Supabase) and generate a new one.
   - Deleting the file in a new commit is **not** enough — the secret still exists in older commits, and automated bots scan public repos within minutes.

---

## AI Tools, Model Tiers, Costs and Privacy

A practical map of the AI tools you will hear about in 2026, why models differ 20×–40× in price, how to read API errors, and how to handle data safely.

---

### 1. Three ways people use AI

| Mode | Examples | How you pay | Best for | When in this course |
| --- | --- | --- | --- | --- |
| **Chat apps** | ChatGPT, Claude, Gemini, Copilot, Grok | Free tier or flat monthly subscription | Learning concepts, drafting, one-off questions | Weeks 0–8 (as a tutor) |
| **APIs** | Claude API, OpenAI API, Gemini API, ElevenLabs | Pay-per-token (or per character/credit) | Building repeatable software, evals, and apps | Weeks 4–8 |
| **AI coding CLIs & agentic IDEs** | **Claude Code**, **OpenAI Codex CLI**, **Snowflake Cortex Code CLI**, **Antigravity** | Subscription plan, free tier, or API billing | Navigating repos, editing files, running tests, querying schemas | Awareness in Week 0; hands-on in Week 7 |

#### Why coding CLIs wait until Week 7

Coding agents are built on the **exact same tool-calling agent loop** you build yourself in Week 6 — except instead of only `get_schema` and `run_sql`, their tools read files, run terminal commands, inspect Git diffs, and (in data-native tools like Snowflake Cortex Code CLI) inspect live database catalogs under RBAC.

- In **Weeks 1–6**, type your own Python so you learn to read code, spot bugs, and explain every line in interviews.
- In **Week 7**, try a coding CLI or agentic IDE to review your app, catch edge cases, or draft tests — always checking every edit with `git diff` before keeping it.

---

### 2. Model tiers: Budget vs. Flagship (a 20×–40× gap)

Every major AI provider offers multiple **tiers** of models. Picking the right tier is often a bigger lever than switching providers. *(Rates below are approximate late-2026 standard API benchmarks — always check each provider's live pricing page before building a real budget.)*

| Tier | Examples | Typical API price (per 1M tokens) | Approx. in ₹ (at ₹93 per USD) | Best used for |
| --- | --- | --- | --- | --- |
| **Budget / Fast** | **GPT-6 Luna**, **Claude Haiku**, **Gemini Flash** | ~$0.10 input / $0.50 output | ~₹9 in / ₹46 out | High-volume, routine, well-defined tasks (classification, summaries, straightforward SQL) |
| **Workhorse / Flagship** | **GPT-6 Sol**, **Claude Sonnet**, **Gemini Pro** | ~$2.00 input / $10.00 output (**20×**) | ~₹186 in / ₹930 out | Complex reasoning, multi-step agents, harder SQL, nuanced writing |
| **Peak / Heavy** | **Claude Opus**, **GPT-6 Astra** | ~$4.00+ input / $20.00+ output (**40×**) | ~₹372+ in / ₹1,860+ out | Hardest architecture, deep analysis, or edge cases where accuracy pays for itself |

#### Always price input and output separately

Output tokens typically cost **5× more** than input tokens:

```text
Cost = (tokens in × input price + tokens out × output price) × number of calls
```

---

### 3. Four practical levers to cut AI bills by 50–90%

1. **Test a budget tier first (model routing):** Run your 20-question eval on both a budget model (like GPT-6 Luna or Claude Haiku) and a flagship model (like GPT-6 Sol or Claude Sonnet). If the budget model scores 18/20 for ₹0.02/query and the flagship scores 19/20 for ₹0.40/query, route simple questions to the budget tier and escalate only hard cases.
2. **Prompt caching:** Reusing the same long system prompt or database schema across calls lets providers serve cached input tokens at **5%–10% of normal input cost** (a 90%–95% discount on that repeated prefix).
3. **Batch APIs:** For overnight jobs, bulk document tagging, or large offline eval suites that can wait up to 24 hours, Batch APIs typically cut input and output prices by **50%**.
4. **Watch coding CLI billing (subscription vs. raw API):** An agentic coding CLI resends your conversation and file context on every tool call (often 20–50 calls in one session). Running it on a raw pay-per-token API key can burn $5 in a single afternoon — use a flat-rate subscription, free tier, or strict spending limit instead.

---

### 4. Open-weight and local models (Ollama, Llama, Qwen, DeepSeek, Sarvam)

Not every model is accessed only through a US cloud API:

- **Open-weight models** (such as Llama, Qwen, DeepSeek, Gemma, or India-focused models like Sarvam) publish their weight files so you or a company can run them on your own servers or a private cloud.
- **Running locally with [Ollama](https://ollama.com/):** On an Apple Silicon Mac (16 GB+ RAM recommended), Ollama lets you download and run smaller open-weight models locally with zero per-token cost and no data leaving your machine.
- **When companies choose open-weight/self-hosted vs. hosted APIs:**
  - Choose **hosted APIs** to start fast, pay only for what you use, and get top accuracy without managing GPUs.
  - Choose **open-weight / self-hosted** when strict data-residency rules forbid external APIs, when massive predictable volume makes renting GPUs cheaper than per-token pricing, or when you need strong regional language support (for example, Indian languages with Sarvam).

---

### 5. Data privacy rules of thumb

- **Free consumer chat apps** may use your chats to improve future models unless you opt out in settings. **Never paste real company databases, customer PII, or confidential contracts into a free chat.**
- **Paid developer APIs** (Claude API, OpenAI API, paid Gemini API) generally do **not** train on your API inputs by default — whereas free API tiers (such as the free Gemini AI Studio tier) may.
- For real company projects in India, check compliance with the **DPDP Act** (Digital Personal Data Protection Act) and your employer's data-handling policy before sending personal data to any external endpoint.

---

### 6. Decoding API & HTTP errors (Weeks 4–8)

When an API call fails, look at the **HTTP status code** in the error message:

| Status code | Meaning | What to check |
| --- | --- | --- |
| `400 Bad Request` | Your request was malformed | Wrong parameter name, typo in `model="..."`, or prompt too large |
| `401 Unauthorized` | Authentication failed | Missing `.env`, forgot `load_dotenv()`, typo in key name, or revoked key |
| `403 Forbidden` | Key is valid, but access is denied | Model not enabled on your account, or billing/region restriction |
| `429 Too Many Requests` | Rate limit or quota exceeded | Sending calls too fast (add a brief pause) **or** prepaid API credit hit $0 |
| `500` / `502` / `503` | Temporary provider outage | Not your bug — wait a few seconds and retry with `try`/`except` |
| `Timeout` | Network or model took too long | Check Wi-Fi, increase timeout slightly, or catch cleanly in `try`/`except` |

---

## Python Virtual Environments, `.env` and Debugging

Everything you need to manage Python packages cleanly, keep API keys out of code, and debug errors calmly.

---

### 1. Virtual environments (`.venv`)

A **virtual environment** is a private copy of Python and installed packages inside your project folder. It stops packages from one project breaking another.

#### Create it once per project

```sh
cd ai-sql
python3 -m venv .venv
```

#### Activate it EVERY time you open a new Terminal

```sh
source .venv/bin/activate
```

When it is active, your prompt starts with `(.venv)`. Inside an active `.venv`, use `python` and `pip` (they point to Python 3.12 inside `.venv`).

> **Common trap:** Opening a **new Terminal window** automatically deactivates `.venv`. If `python` says `command not found` or `ModuleNotFoundError`, check whether `(.venv)` is in your prompt and run `source .venv/bin/activate` again.

#### Installing packages and `requirements.txt`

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

### 2. Keeping secrets in `.env` (better than hardcoding)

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

#### How this works on Streamlit Community Cloud (Week 8)

- Locally, `load_dotenv()` reads your `.env` file (or you can put local Streamlit secrets in `.streamlit/secrets.toml`, also in `.gitignore`).
- On **Streamlit Community Cloud**, paste the same `KEY = "value"` pairs into **App settings → Secrets**. Top-level secrets are exposed in both `st.secrets["KEY"]` and `os.environ["KEY"]`, so a helper like `os.getenv("DATABASE_URL") or st.secrets.get("DATABASE_URL")` works both locally and online.

---

### 3. Reading Python errors (tracebacks)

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

#### Common beginner errors decoded

| Error | Usual cause | Quick fix |
| --- | --- | --- |
| `ModuleNotFoundError: No module named 'anthropic'` | `.venv` is not active, or VS Code is using system Python | Run `source .venv/bin/activate` or select `.venv` in VS Code |
| `FileNotFoundError` or empty SQLite schema | Terminal is in the wrong folder, or filename case differs | Check `pwd` and `ls`; open SQLite with `sqlite3.connect("file:chinook.db?mode=ro", uri=True)` |
| `AuthenticationError` / missing API key | `.env` not loaded, typo in variable name, or `~/.zshrc` not reloaded | Check `load_dotenv()` and print `bool(os.getenv("ANTHROPIC_API_KEY"))` (never print the key itself) |
| `ImportError: no pq wrapper available` | Installed `psycopg` instead of `psycopg[binary]` | Run `pip install "psycopg[binary]"` |
| `zsh: no matches found: psycopg[binary]` | Unquoted square brackets in macOS `zsh` | Wrap in quotes: `pip install "psycopg[binary]"` |

---

### 4. Catching errors with `try` / `except`

In Week 4 (looping over 20 test questions) and Week 7 (the web app), one invalid SQL query or temporary API timeout should **not** crash the entire program:

```python
try:
    rows = db.execute(sql).fetchall()
except Exception as err:
    print("Query failed:", err)
    rows = []
```

#### Asking an AI assistant for debugging help

If you are stuck for more than 30 minutes:

1. Copy the **exact error message** (the full traceback).
2. Share only the **10–20 lines of code** around the failing line.
3. Ask: *"Explain why this error happens and what I should check — do not rewrite the whole script."*
4. **Never paste API keys, database passwords, or connection strings into any chat.**

---

## Supabase and Postgres Tips

Practical notes for connecting Python and Streamlit to hosted Postgres on Supabase (Weeks 5 to 8).

---

### 1. Use the Session Pooler connection string

Supabase offers a **Direct connection** (IPv6-only on free projects) and a **Session pooler** connection (IPv4 + IPv6).

- Many home broadband connections in India — and **Streamlit Community Cloud** — cannot reach Supabase's IPv6-only direct address.
- **Always use the Session pooler URI** (port `5432`, host ending in `.pooler.supabase.com`) from Supabase's **Connect** dialog.
- **Important username format:** Through the pooler, the username is **`<role_name>.<project_ref>`** — not just `<role_name>`. For example, if your project ref is `abcdefghijkl` and your custom role is `app_reader`, the username is:
  ```text
  app_reader.abcdefghijkl
  ```

---

### 2. Install `psycopg[binary]`

Use `psycopg` (version 3) with the `[binary]` extra so you do not need to install Postgres or `libpq` locally on your Mac or on Streamlit Community Cloud:

```sh
pip install "psycopg[binary]"
```

And in `requirements.txt`, write:

```text
psycopg[binary]
```

*(Note the quotes in Terminal: macOS `zsh` treats unquoted `[binary]` as a filename wildcard.)*

---

### 3. Loading `Chinook_PostgreSql.sql` into Supabase (Week 6)

1. Download `Chinook_PostgreSql.sql` from [lerocha/chinook-database](https://github.com/lerocha/chinook-database).
2. Remove the first few lines that run `DROP DATABASE`, `CREATE DATABASE`, and `\c chinook` — Supabase's SQL Editor connects to the existing `postgres` database and rejects `\c`.
3. Paste the rest into the Supabase SQL Editor and run it.
   - If the browser SQL Editor feels slow or times out on the large `INSERT` section, you can split the file in two (table creation first, then `INSERT`s) or run it from Python using `psycopg` with your admin connection string.
4. Notice table names in the Postgres version are lowercase with underscores (`invoice_line`, not `InvoiceLine`). Verify your test sheet queries against Postgres.

---

### 4. The two-role security pattern (Week 7)

Never let an LLM's SQL run as the `postgres` admin user — and do **not** mix `default_transaction_read_only = on` with `INSERT` logging on the same role, because PostgreSQL will reject `INSERT INTO query_logs` inside a read-only transaction.

Instead, split permissions across **two dedicated least-privilege roles**:

#### Role 1: `app_reader` — used ONLY by `run_sql()` for model-generated SQL

```sql
CREATE ROLE app_reader LOGIN PASSWORD 'choose-a-strong-password-1';

REVOKE ALL ON SCHEMA public FROM app_reader;
GRANT USAGE ON SCHEMA public TO app_reader;

-- Grant SELECT only on the Chinook tables (never on query_logs!)
GRANT SELECT ON
  album, artist, customer, employee, genre,
  invoice, invoice_line, media_type, playlist, playlist_track, track
TO app_reader;

-- Defense in depth: force read-only transactions and cap slow queries
ALTER ROLE app_reader SET default_transaction_read_only = on;
ALTER ROLE app_reader SET statement_timeout = '5s';
```

#### Role 2: `app_logger` — used ONLY by your app's own logging code

```sql
CREATE TABLE IF NOT EXISTS query_logs (
  id BIGSERIAL PRIMARY KEY,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  question TEXT NOT NULL,
  steps INT,
  sql_queries TEXT,
  input_tokens INT,
  output_tokens INT,
  cost_inr NUMERIC(10, 4),
  duration_sec NUMERIC(10, 2)
);

CREATE ROLE app_logger LOGIN PASSWORD 'choose-a-strong-password-2';

REVOKE ALL ON SCHEMA public FROM app_logger;
GRANT USAGE ON SCHEMA public TO app_logger;
GRANT INSERT ON TABLE query_logs TO app_logger;
GRANT USAGE, SELECT ON SEQUENCE query_logs_id_seq TO app_logger;
```

*(If you also want a global daily question cap in the app, either grant `SELECT (id, created_at)` on `query_logs` to `app_logger` so it can run `SELECT COUNT(*) FROM query_logs WHERE created_at > NOW() - INTERVAL '1 day'`, or check the count with a small `SECURITY DEFINER` function — keeping `app_reader` completely unable to see `query_logs`.)*

#### Verify the guardrails

Connect as `app_reader.<project_ref>` and confirm that **all** of these fail at the database level:

- `DELETE FROM invoice WHERE invoice_id = 1;` → permission denied / read-only transaction
- `WITH x AS (DELETE FROM invoice WHERE invoice_id = 1 RETURNING *) SELECT * FROM x;` → blocked by the role, even though it contains `SELECT`
- `SELECT * FROM query_logs;` → permission denied for table `query_logs`

---

### 5. Free-tier sleep and pause limits

- **Streamlit Community Cloud:** Free apps sleep after ~12 hours with no visitors (they wake up when someone opens the link and clicks the wake button).
- **Supabase:** Free projects pause after 7 days of inactivity. Restore the project from the Supabase dashboard the day before any demo or interview.
