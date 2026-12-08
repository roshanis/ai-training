# Week 1: Set up and the big picture

Prashant gets his Mac ready, sees the big picture of AI, and starts Python.

## Learning goals

By Saturday, Prashant can:

1. Set up Python, VS Code and GitHub on his Mac.
2. Explain how a model that learns from examples differs from a program someone wrote.
3. Explain what changes inside a model when it is trained.
4. Write and run small Python programs (Python for Everybody, chapters 1 to 3).

## Lecture

Slides: Week 1 deck (Week1_Set_up_and_the_big_picture.pdf). Go through it at the start of the week. Its main ideas:

- **Rules versus learning**
- **A model is a big file of numbers**
- **Training is a loop**
- **Five assistants, one idea**

## Readings and videos

- Andrej Karpathy, [Intro to Large Language Models](https://www.youtube.com/watch?v=zjkBMFhNj_g) (video, about 1 hour).
- [Python for Everybody](https://www.py4e.com/), chapters 1 to 3.
- GitHub's [Hello World](https://docs.github.com/en/get-started/start-your-journey/hello-world) guide.

## Day by day

### Monday: Set up the Mac (1.5 hours)

- Check the chip: Apple menu, then About This Mac. "Apple M1" or later is Apple Silicon. "Intel" means an older Mac; one step in week 5 changes for it.
- Open Terminal (Applications, then Utilities). Run `xcode-select --install`. This installs Apple's command line tools, which include Git.
- From the [macOS page on python.org](https://www.python.org/downloads/macos/), install Python 3.12, not the newest version. Some tools used later lag behind the newest Python. When it finishes, open the Python 3.12 folder in Applications and double-click Install Certificates.command. Without this step Python cannot make secure web calls.
- Check it worked: in a new Terminal window, `python3 --version` should print 3.12. On a Mac, always type `python3` and `pip3`, not `python` and `pip`, until week 4 sets up a project folder.
- If a step fails, stop at 1.5 hours and finish on Tuesday.

### Tuesday: Tools and the journal (1.5 hours)

- Install [VS Code](https://code.visualstudio.com/) for Mac.
- Create a GitHub account and work through GitHub's Hello World guide.
- Start the learning journal: one GitHub repository with a README he adds a few lines to each day.

### Wednesday: The big picture (1.5 hours)

- Watch Karpathy's Intro to Large Language Models (about 1 hour).
- While watching, write down every term he could not explain to a friend. He will cross them off over the course.

### Thursday: Try the assistants, first Python (1.5 hours)

- Open free accounts on Claude, ChatGPT and Gemini. Ask all three the same question from his business work and note how the answers differ. Copilot and Grok can wait.
- Python, 45 minutes: chapter 1. Type and run the examples in VS Code.

### Friday: From rules to learning (1.5 hours)

- Read this week's slides on rules versus learning and on training.
- Exercise: in a spreadsheet, list 10 flats with size and price. Guess a line (price = a × size + b), measure the total error, change a and b, and measure again. Do this five times. That loop of guess, measure, adjust is what training is.

### Saturday: Python lab (4 hours)

- Python for Everybody chapters 2 (variables) and 3 (if statements). Type and run every example, and do the exercises at the end of each chapter.
- Finish anything left from the week.
- Journal: one page, in his own words, on "what is a model?"

## Due Saturday

- `python3 --version` prints 3.12 on his Mac.
- A GitHub journal repository with an entry for each day.
- The flats spreadsheet with five rounds of guess, measure, adjust.

## Explain-it checks this week

From the Explain-it checklist tab: Machine learning, Training.

Sunday: day off.


# Week 2: How language models work

Tokens, next-token prediction, embeddings, attention, how assistants are made, and why they make things up. The week ends with his first talk.

## Learning goals

By Saturday, Prashant can:

1. Explain tokens and why they drive cost and limits.
2. Explain how a model writes a whole answer one token at a time.
3. Explain embeddings and attention in plain words.
4. Explain how a text-predictor becomes an assistant, and why it sometimes makes things up.
5. Give a 10-minute talk on how a chat assistant answers a question, with no slides.

## Lecture

Slides: Week 2 deck (Week2_How_language_models_work.pdf). Go through it at the start of the week. Its main ideas:

- **Tokens**
- **Next-token prediction**
- **Embeddings and attention**
- **From text-predictor to assistant**
- **Context window and temperature**
- **Why models make things up**

## Readings and videos

- [Tiktokenizer](https://tiktokenizer.vercel.app/), to see text cut into tokens.
- 3Blue1Brown, [Transformers, the tech behind LLMs](https://www.3blue1brown.com/lessons/gpt), and [Attention in transformers](https://www.3blue1brown.com/lessons/attention) if time allows.
- Karpathy, [Deep Dive into LLMs like ChatGPT](https://www.youtube.com/watch?v=7xTGNNLPyMI). It runs over 3 hours: the first hour this week, the rest by week 4.
- Python for Everybody, chapters 4 and 5.

## Day by day

### Monday: Tokens and next-token prediction (1.5 hours)

- Read the slides on tokens and next-token prediction.
- Exercise: paste these into Tiktokenizer and count tokens: an English sentence, a SQL query, the same sentence in Hindi or another Indian language he reads, a 7-digit number, and the word "strawberry". Note which cost more and why models struggle to count letters.

### Tuesday: Embeddings and attention (1.5 hours)

- Watch 3Blue1Brown's Transformers lesson.
- Exercise: write 10 short business sentences. Guess which pairs mean nearly the same thing and score each pair 0 to 5. Keep the sheet for week 5.

### Wednesday: Python (1.5 hours)

- Python for Everybody chapter 4 (functions), with its exercises.

### Thursday: How assistants are made (1.5 hours)

- Read the slides on pretraining, fine-tuning, the context window and temperature (45 minutes).
- Python, 45 minutes: start chapter 5 (loops).

### Friday: Why models make things up (1.5 hours)

- Watch the first hour of Karpathy's Deep Dive.
- Exercise: ask an assistant about a made-up company's leave policy and watch it invent one. Then paste a short real policy into the chat and ask again.

### Saturday: A language model in SQL, and the first talk (4 hours)

- Exercise, the DBA one: build a tiny language model in SQL. Save a few pages of any English text as book.txt. In Terminal, turn it into one word per line with `tr -s '[:space:]' '\n' < book.txt > words.txt`. Open SQLite, which comes with the Mac, with `sqlite3 words.db`. Run `CREATE TABLE words(w TEXT);` then `.import words.txt words`.
- Count word pairs with a self-join: `SELECT a.w, b.w AS next_w, COUNT(*) AS n FROM words a JOIN words b ON b.rowid = a.rowid + 1 GROUP BY 1, 2 ORDER BY n DESC;` To generate text, start with a word, pick its most common next word, and repeat. This is a "bigram model". An LLM is the same idea with far more context and far better scoring.
- Finish Python chapter 5.
- Check 1 with Roshan: a 10-minute talk, no slides, titled "How a chat assistant answers a question". It must cover tokens, next-token prediction, training, the context window and hallucination.

## Due Saturday

- The bigram SQL and a few lines of generated text in the journal.
- The 10-minute talk, given to Roshan.

## Explain-it checks this week

From the Explain-it checklist tab: Token, Next-token prediction, Embedding, Attention and transformer, Pretraining and fine-tuning, Context window, Temperature, Hallucination.

## Check with Roshan

Check 1 with Roshan, 45 minutes: the 10-minute talk, then questions. Saturday, 8:30 AM in Minneapolis, 8:00 PM in India.

Sunday: day off.


# Week 3: Prompting, testing and more Python

Prashant learns to write prompts that work, to test them properly, and to count what they cost. Python continues.

## Learning goals

By Saturday, Prashant can:

1. Write a full prompt brief and show why it beats a one-line prompt.
2. Get output a program can use, such as JSON or a table.
3. Build a test set with known answers and score a prompt against it.
4. Estimate the monthly cost of an AI feature in rupees.
5. Use strings, files, lists and dictionaries in Python (chapters 6 to 9).

## Lecture

Slides: Week 3 deck (Week3_Prompting_testing_and_more_Python.pdf). Go through it at the start of the week. Its main ideas:

- **What a good prompt holds**
- **Output a program can use**
- **Evals: proof, not a feeling**
- **Counting cost**

## Readings and videos

- Anthropic's [interactive prompt engineering tutorial](https://github.com/anthropics/prompt-eng-interactive-tutorial), chapters 1 to 9. Read each chapter on GitHub and try its exercises in the free Claude chat; no API key is needed this way.
- The [Chinook sample database](https://github.com/lerocha/chinook-database), a music store with customers, invoices and tracks.
- Hamel Husain, "Your AI Product Needs Evals", on [hamel.dev](https://hamel.dev/).
- Python for Everybody, chapters 6 to 9.

## Day by day

### Monday: Prompting (1.5 hours)

- Prompt tutorial chapters 1 to 4.
- Exercise: take one real task from his business work, such as summarising a vendor contract. Write a one-line prompt, then a full brief. Compare the two answers in the journal.

### Tuesday: Structured output (1.5 hours)

- Prompt tutorial chapters 5 to 9.

### Wednesday: SQL from English (1.5 hours)

- Download Chinook and save the SQLite file as chinook.db.
- Paste its schema into a chat and ask ten business questions in English. Run each SQL answer in SQLite and mark it right or wrong.

### Thursday: Evals and cost (1.5 hours)

- Turn the ten Chinook questions into a test sheet of 20, each with the correct result. Write the questions so they work whatever years the data covers, such as "the last full year in the data".
- Estimate the monthly cost, in rupees, of 1,000 questions a day.
- Read Hamel Husain's "Your AI Product Needs Evals".

### Friday: Python (1.5 hours)

- Python for Everybody chapters 6 (strings) and 7 (files).

### Saturday: Python lab (4 hours)

- Chapters 8 (lists) and 9 (dictionaries).
- Exercise: rewrite one of his old SQL reports as a small Python program that reads a CSV and prints the same totals.

## Due Saturday

- A 20-question test sheet with correct results.
- A cost estimate in rupees, with the working shown.
- The CSV report program on GitHub.

## Explain-it checks this week

From the Explain-it checklist tab: Prompt, Structured output, Eval, Cost per call.

Sunday: day off.


# Week 4: The first API call

Prashant connects Python to a model and builds text_to_sql.py, a script that turns an English question into SQL, runs it and reports a test score.

## Learning goals

By Saturday, Prashant can:

1. Use Python with SQLite.
2. Set up a project folder and keep API keys safe.
3. Explain what an API call sends and what comes back.
4. Build text_to_sql.py and measure it against his test sheet.
5. Run the same script on Claude and on OpenAI, and compare score, cost and speed.

## Lecture

Slides: Week 4 deck (Week4_The_first_API_call.pdf). Go through it at the start of the week. Its main ideas:

- **What an API call holds**
- **An API key is a password**
- **How text_to_sql.py works**
- **Same script, two providers**

## Readings and videos

- Python for Everybody, the chapter on databases, with Python's [sqlite3 module](https://docs.python.org/3/library/sqlite3.html) as reference.
- The Claude [Get started](https://platform.claude.com/docs/en/get-started) page.
- The [OpenAI API quickstart](https://developers.openai.com/api/docs/quickstart), Python version.
- Optional: the [Gemini API quickstart](https://ai.google.dev/gemini-api/docs/quickstart).
- The rest of Karpathy's Deep Dive, if not finished.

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

From the Explain-it checklist tab: API, Text-to-SQL, Choosing a model.

## Check with Roshan

Check 2 with Roshan, 45 minutes: the line-by-line walk-through of text_to_sql.py. Saturday, 8:30 AM in Minneapolis, 8:00 PM in India.

Sunday: day off.
