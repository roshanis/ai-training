# Problem set 4: The first API call

Do this after [Lecture 4](../lectures/week-4-the-first-api-call/README.md). Monday to Friday about 1.5 hours a day, Saturday about 4 hours.

## Day by day

### Monday: Python with SQLite (1.5 hours)

- The databases chapter of Python for Everybody.
- Exercise: open `chinook.db` from Python, run five queries and print the results.

### Tuesday: Project folder and API keys (1.5 hours)

- Make a folder called `ai-sql`, copy `chinook.db` into it, and create a `.gitignore` right away listing `.venv/`, `.env`, `__pycache__/`, `.DS_Store`, and `*.db` (see the [Git and GitHub guide](../guides/git-and-github.md)).
- In Terminal inside `ai-sql`, run `python3 -m venv .venv` and `source .venv/bin/activate`, then `pip install anthropic openai python-dotenv`. Remember: **every time you open a new Terminal window, run `source .venv/bin/activate` again** (look for `(.venv)` in the prompt), and select `.venv` as your Python interpreter in VS Code (see [Python venv, `.env` and Debugging](../guides/python-env-and-debugging.md)).
- Create a Claude API key in the Claude Console, add about $5 (about ₹465) of credit, and set a monthly spending limit. Your card must allow international online payments; many Indian cards need this switched on in the bank's app.
- Create an OpenAI API key on the OpenAI platform the same way: about $5 of prepaid credit, auto recharge off, and a monthly budget.
- Create a file named `.env` inside `ai-sql` with `ANTHROPIC_API_KEY=...` and `OPENAI_API_KEY=...` (because `.env` is in `.gitignore`, Git will never commit it). Keep the [API error codes table](../guides/ai-tools-and-costs.md) handy in case a call returns `401` or `429`.

### Wednesday: First API call (1.5 hours)

- Read the Claude Get started page.
- Start from the skeleton below, saved as `text_to_sql.py`. Replace `MODEL_NAME` with the lowest-cost standard (non-thinking) Claude model from the docs (such as Claude Haiku). Then read every line until you can explain it.

```python
import re
import sqlite3
import anthropic
from dotenv import load_dotenv

load_dotenv()  # loads ANTHROPIC_API_KEY from .env

client = anthropic.Anthropic()
db = sqlite3.connect("file:chinook.db?mode=ro", uri=True)  # read-only; fails loudly if file is missing


def get_schema():
    rows = db.execute("SELECT sql FROM sqlite_master WHERE type='table'").fetchall()
    return "\n".join(r[0] for r in rows if r[0])


def clean_sql(text):
    # Strip optional markdown code fences (sql / SQL / sqlite)
    text = re.sub(r"^`{3}[a-zA-Z]*\s*", "", text.strip())
    text = re.sub(r"\s*`{3}$", "", text)
    return text.strip()


def ask(question):
    reply = client.messages.create(
        model="MODEL_NAME",
        max_tokens=500,
        system="Write one SQLite SELECT query that answers the question. Reply with the SQL only.",
        messages=[{"role": "user", "content": get_schema() + "\n\nQuestion: " + question}],
    )
    sql = clean_sql(reply.content[0].text)
    print(sql)
    try:
        print(db.execute(sql).fetchall())
    except sqlite3.Error as err:
        print("SQL error:", err)
    print("tokens in:", reply.usage.input_tokens, "tokens out:", reply.usage.output_tokens)


ask("Which 5 customers spent the most?")
```

### Thursday: Testing it (1.5 hours)

- Extend the script: loop over your 20-question test sheet, catch SQL and API errors with `try`/`except` so one bad query does not stop the run, record right or wrong, and add up the cost (pricing input and output tokens separately).
- Run `git status` and `git diff` to check that `.env`, `.venv/` and your keys appear nowhere, then push to GitHub.

### Friday: Compare providers & model tiers (1.5 hours)

- Read the OpenAI API quickstart. OpenAI's Responses API looks a little different from Claude's, but does the same job.
- Add the function below to `text_to_sql.py`. Replace `OPENAI_MODEL_NAME` with a budget-tier model from OpenAI's pricing page (such as **GPT-6 Luna**).

```python
from openai import OpenAI

openai_client = OpenAI()  # reads OPENAI_API_KEY from .env


def ask_openai(question):
    response = openai_client.responses.create(
        model="OPENAI_MODEL_NAME",
        instructions="Write one SQLite SELECT query that answers the question. Reply with the SQL only.",
        input=get_schema() + "\n\nQuestion: " + question,
    )
    sql = clean_sql(response.output_text)
    print(sql)
    try:
        print(db.execute(sql).fetchall())
    except sqlite3.Error as err:
        print("SQL error:", err)
    print("tokens in:", response.usage.input_tokens, "tokens out:", response.usage.output_tokens)
```

- Run all 20 test questions on your budget Claude model, your budget OpenAI model (**GPT-6 Luna**), and **one flagship model** (such as **GPT-6 Sol** or **Claude Sonnet** — running 20 short queries costs only a few rupees). In `README.md`, add a table comparing score, cost per question in rupees, and seconds per question across all three.
- Optional: try Google's model too, with `pip install google-genai` and a free key from Google AI Studio. Free limits are small and change often, and Google may use free-tier inputs to improve its products, so do not paste work data in.

### Saturday: Improve the score, and Check 2 (4 hours)

- For each wrong answer, change the prompt and rerun the test across your models. Record the score before and after in `README.md`, with the cost per question in rupees — note whether prompt engineering lets a budget model match a 20× pricier flagship model!
- Check 2 with Roshan: walk through `text_to_sql.py` line by line, then explain what happens between pressing Enter and seeing the answer, and why one provider or tier scored better than another.

## Due Saturday

- `text_to_sql.py` on GitHub, working with both Claude and OpenAI.
- A README with the test score before and after, and a table comparing providers and tiers (budget vs. flagship) on score, cost per question in rupees, and speed.

## Explain-it checks this week

From the [Explain-it checklist](../explain-it-checklist.md): API, Text-to-SQL, Choosing a model.

## Check with Roshan

Check 2 with Roshan, 45 minutes: the line-by-line walk-through of text_to_sql.py. Saturday, 8:30 AM in Minneapolis, 8:00 PM in India (7:00 PM after US DST starts on 14 March 2027).

Sunday: day off.
