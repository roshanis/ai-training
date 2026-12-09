# Git and GitHub Basics

Think of **Git** as a transaction log and snapshot system on your Mac — every commit is a named savepoint you can inspect or roll back to. **GitHub** is the remote copy where your code lives online and where employers can see your work.

---

## 1. One-time setup on your Mac

Run these once after `xcode-select --install` (replace with your name and the email on your GitHub account):

```sh
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
git config --global init.defaultBranch main
```

### Signing in to GitHub from Terminal

GitHub no longer accepts your account password in Terminal when pushing code. Pick **one** of these easy methods:

- **Option A — VS Code (easiest if you already have VS Code):** Sign in to GitHub inside VS Code (Account icon in the bottom-left corner). When you clone or push from VS Code's Source Control panel or Terminal, VS Code handles login automatically.
- **Option B — GitHub CLI (`gh`):** Install from [cli.github.com](https://cli.github.com/) (or `brew install gh` if you have Homebrew), then run:
  ```sh
  gh auth login
  ```
  Choose **GitHub.com → HTTPS → Login with a web browser** and follow the prompt.

---

## 2. Create `.gitignore` BEFORE your first commit

Every Python project folder should have a `.gitignore` file **before** you run `git add`. Without it, you can accidentally commit `.venv/` (hundreds of megabytes — GitHub rejects files over 100 MB) or your `.env` secrets file.

Save this as `.gitignore` in the root of your project folder:

```gitignore
# Python virtual environment and cache
.venv/
__pycache__/
*.pyc

# Secrets — NEVER commit these
.env
.streamlit/secrets.toml

# Local macOS and large local files
.DS_Store
*.db
```

*(If you want `chinook.db` left out of GitHub because it is a public sample download, `*.db` keeps your repo small and clean. Add a note in your README showing where to download it.)*

---

## 3. Starting a repository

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

## 4. The daily 6 commands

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

## 5. Secret safety checklist (run before every push)

Before pushing a project that uses API keys or database passwords:

1. Run `git status` — confirm `.env`, `.streamlit/secrets.toml`, and `.venv/` do **not** appear.
2. Run `git diff --staged` — scan for `sk-`, `postgres://`, or passwords.
3. **If a key or password ever gets pushed to GitHub:**
   - **Revoke / delete the key immediately** in the provider's Console (Claude, OpenAI, ElevenLabs, or Supabase) and generate a new one.
   - Deleting the file in a new commit is **not** enough — the secret still exists in older commits, and automated bots scan public repos within minutes.

Back to: [Guides index](README.md) · [Course home](../README.md)
