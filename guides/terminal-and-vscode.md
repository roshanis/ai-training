# Terminal, VS Code and Markdown

A quick survival guide for macOS Terminal (`zsh`), VS Code, and Markdown.

---

## 1. Everyday Mac Terminal commands

Open Terminal from **Applications → Utilities → Terminal** (or press `Cmd + Space`, type `Terminal`, press Enter).

| Command | What it does | Example |
| --- | --- | --- |
| `pwd` | Print the folder you are currently in | `pwd` |
| `ls` | List files in the current folder (`ls -la` shows hidden files like `.env` and `.gitignore`) | `ls -la` |
| `cd <folder>` | Move into a folder (`cd ..` goes up one level; `cd ~` goes home) | `cd ~/ai-sql` |
| `mkdir <name>` | Create a new folder | `mkdir ai-sql` |
| `cat <file>` | Print a short file in Terminal | `cat requirements.txt` |
| `clear` | Clear the screen | `clear` |

### Four shortcuts that save time

- **Tab:** Autocompletes file and folder names so you do not have to type them in full.
- **Up arrow (`↑`):** Recalls your previous commands.
- **`Ctrl + C`:** Stops a running script or local web server (like `streamlit run app.py`).
- **Quotes for spaces or brackets:** On macOS `zsh`, wrap folder names with spaces or package extras with brackets in quotes — for example, `pip install "psycopg[binary]"`.

### Editing hidden files (like `~/.zshrc` or `.env`)

Files starting with a dot (`.`) are hidden in Finder. You can open or create them from Terminal:

- In VS Code (easiest): `code ~/.zshrc` (if `code` is not found yet, open VS Code, press `Cmd + Shift + P`, and run **Shell Command: Install 'code' command in PATH**).
- In Terminal with `nano`: `nano ~/.zshrc` — type your edits, press `Ctrl + O` then Enter to save, and `Ctrl + X` to exit.
- After changing `~/.zshrc`, either open a **new Terminal window** or run `source ~/.zshrc`.

---

## 2. VS Code essentials

After installing [VS Code](https://code.visualstudio.com/):

1. **Install the Python extension:** Click the Extensions icon on the left sidebar (four squares), search for **Python** (by Microsoft), and click **Install**.
2. **Open a folder, not a single file:** Use **File → Open Folder** and pick your project folder (for example, `ai-sql`). That makes file paths like `chinook.db` and `.env` work reliably.
3. **Use the built-in Terminal:** Press ``Ctrl + ` `` (backtick, above Tab) or open **Terminal → New Terminal**. It automatically starts inside your open project folder.
4. **Select your `.venv` interpreter (critical from Week 4 onward):**
   - Press `Cmd + Shift + P`, type **Python: Select Interpreter**, and choose the one inside `.venv` (for example, `./.venv/bin/python`).
   - If you skip this, clicking the Play button in VS Code runs the system Python instead of `.venv` and fails with `ModuleNotFoundError`.

---

## 3. Markdown in 2 minutes

GitHub renders `.md` files (such as `README.md` in your learning journal and project repos) cleanly when you use a few simple symbols:

````markdown
# Main heading
## Sub-heading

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

Back to: [Guides index](README.md) · [Course home](../README.md)
