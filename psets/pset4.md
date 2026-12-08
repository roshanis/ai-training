# Problem set 4: The first API call

Do this after [Lecture 4](../lectures/week-4-the-first-api-call/README.md). Monday to Friday about 1.5 hours a day, Saturday about 4 hours.

## Day by day

### Monday: Python with SQLite (1.5 hours)

- The databases chapter of Python for Everybody.
- Exercise: open chinook.db from Python, run five queries and print the results.

### Tuesday: Project folder and API keys (1.5 hours)

- Make a folder called ai-sql, then in Terminal run `cd ai-sql`, `python3 -m venv .venv` and `source .venv/bin/activate`. From now on `python` and `pip` work inside this folder. Then `pip install anthropic openai`.
- Create a Claude API key in the Claude Console, add about $5 (about ₹465) of credit, and set a monthly spending limit. His card must allow international online payments; many Indian cards need this switched on in the bank's app.
- Create an OpenAI API key on the OpenAI platform the same way: about $5 of prepaid credit, auto recharge off, and a monthly budget.
- On the Mac, add two lines such as `export ANTHROPIC_API_KEY="..."` and `export OPENAI_API_KEY="..."` to the file `~/.zshrc`, then open a new Terminal window.

### Wednesday: First API call (1.5 hours)

- Read the Get started page.
- Start from the skeleton below, saved as text_to_sql.py. Replace MODEL_NAME with the cheapest current model name from the Claude docs. Then read every line until he can explain it.

````python
import sqlite3
import anthropic

client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY
db = sqlite3.connect("chinook.db")

def get_schema():
    rows = db.execute("SELECT sql FROM sqlite_master WHERE type='table'").fetchall()
    return "\n".join(r[0] for r in rows if r[0])

def ask(question):
    reply = client.messages.create(
        model="MODEL_NAME",
        max_tokens=500,
        system="Write one SQLite SELECT query that answers the question. Reply with the SQL only.",
        messages=[{"role": "user", "content": get_schema() + "\n\nQuestion: " + question}],
    )
    sql = reply.content[0].text.replace("```sql", "").replace("```", "").strip()
    print(sql)
    print(db.execute(sql).fetchall())
    print("tokens in:", reply.usage.input_tokens, "tokens out:", reply.usage.output_tokens)

ask("Which 5 customers spent the most?")
````

### Thursday: Testing it (1.5 hours)

- Extend the script: loop over the 20-question test sheet, record right or wrong, and add up the cost.
- Push it to GitHub. Check the key is not in any file first.

### Friday: The same test on OpenAI (1.5 hours)

- Read the OpenAI API quickstart. OpenAI's Responses API looks a little different from Claude's, but does the same job.
- Add the function below to text_to_sql.py. Replace OPENAI_MODEL_NAME with a low-cost current model from OpenAI's pricing page.

````python
from openai import OpenAI

openai_client = OpenAI()  # reads OPENAI_API_KEY

def ask_openai(question):
    response = openai_client.responses.create(
        model="OPENAI_MODEL_NAME",
        instructions="Write one SQLite SELECT query that answers the question. Reply with the SQL only.",
        input=get_schema() + "\n\nQuestion: " + question,
    )
    sql = response.output_text.replace("```sql", "").replace("```", "").strip()
    print(sql)
    print(db.execute(sql).fetchall())
    print("tokens in:", response.usage.input_tokens, "tokens out:", response.usage.output_tokens)
````

- Run the 20 test questions on both models. In the README, add a table with each model's score, cost per question in rupees, and seconds per question.
- Optional: try Google's model too, with `pip install google-genai` and a free key from Google AI Studio. Free limits are small and change often, and Google may use free-tier inputs to improve its products, so don't paste work data in.

### Saturday: Improve the score, and check 2 (4 hours)

- For each wrong answer, change the prompt and rerun the test on both models. Record the score before and after in the README, with the cost per question in rupees.
- Check 2 with Roshan: walk him through text_to_sql.py line by line, then explain what happens between pressing Enter and seeing the answer, and why one model scored better than the other.

## Due Saturday

- text_to_sql.py on GitHub, working with both Claude and OpenAI. The README has the test score before and after, and a table comparing the two models on score, cost per question in rupees, and speed.

## Explain-it checks this week

From the [Explain-it checklist](../explain-it-checklist.md): API, Text-to-SQL, Choosing a model.

## Check with Roshan

Check 2 with Roshan, 45 minutes: the line-by-line walk-through of text_to_sql.py. Saturday, 8:30 AM in Minneapolis, 8:00 PM in India.

Sunday: day off.
