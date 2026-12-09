# Week 0: Prep and developer basics (optional)

Optional self-paced prep (~7.5 hours) before Week 1: set up your Mac, VS Code, Python 3.12, Git/GitHub, and map out AI tools, model tiers and costs. Already comfortable with these? Skip straight to Week 1.

## Learning goals

Before Week 1 starts, you can:

1. Navigate macOS Terminal, install Python 3.12, and run scripts in VS Code.
2. Use Git and GitHub locally (status, diff, add, commit, push) with a safe .gitignore.
3. Tell apart chat apps, APIs, and AI coding CLIs (Claude Code, Codex, Cortex, Antigravity).
4. Explain model tiers (budget vs. flagship), data privacy basics, and subscription vs. API billing.

## Lecture

Slides: Week 0 deck (`Week0_Prep_and_developer_basics.pdf`). Go through it at the start of the week. Its main ideas and key notes:

- **Your local toolbox:** Experienced developers who already use Python, VS Code and Git can check the Week 0 checklist in 5 minutes and jump straight into Week 1.
- **Three ways to use AI:** Coding CLIs and agentic IDEs run the exact same tool-calling agent loop you will build from scratch in Week 6 — knowing how they work prevents blind copy-pasting.
- **Model tiers and open weights:** Picking the right tier within a provider often saves far more money than switching providers. You will measure this directly on your own eval in Week 4.
- **Privacy and billing basics:** Always check provider privacy terms and India's DPDP Act before sending real personal or company data to any AI service.

## Readings and videos

- Terminal, VS Code and Markdown guide (see 05_Developer_basics_guides.md).
- Git and GitHub guide (see 05_Developer_basics_guides.md) and GitHub's [Hello World](https://docs.github.com/en/get-started/start-your-journey/hello-world) guide.
- AI Tools, Model Tiers, Costs and Privacy guide (see 05_Developer_basics_guides.md).

## Day by day

### Monday: Mac Terminal & Python 3.12 (1 hour)

- Check the chip: Apple menu, then About This Mac. "Apple M1" or later is Apple Silicon. "Intel" means an older Mac; one step in week 5 changes for it.
- Open Terminal (Applications, then Utilities; follow Terminal, VS Code and Markdown (see 05_Developer_basics_guides.md)). Run `xcode-select --install` to install Apple's command line tools, including Git.
- From the [macOS page on python.org](https://www.python.org/downloads/macos/), install Python 3.12, not the newest version (some AI libraries lag behind the newest release). Open the Python 3.12 folder in Applications and double-click `Install Certificates.command` so Python can make secure web calls.
- Open a new Terminal window and confirm `python3 --version` prints 3.12. Practise `pwd`, `ls`, `cd`, `mkdir`, and `Ctrl + C`.

### Tuesday: VS Code & Markdown (1 hour)

- Install [VS Code](https://code.visualstudio.com/) for Mac and add Microsoft's **Python** extension.
- Open a practice folder via **File → Open Folder**, open the built-in Terminal (``Ctrl + ` ``), and run a 1-line `hello.py` script (`print("ready")`).
- Skim the 2-minute Markdown section in Terminal, VS Code and Markdown (see 05_Developer_basics_guides.md) so your daily journal and README tables look clean on GitHub.

### Wednesday: Git, GitHub & .gitignore (1.5 hours)

- Create a GitHub account and work through GitHub's browser-based Hello World guide.
- Follow Git and GitHub (see 05_Developer_basics_guides.md) for local setup: run `git config` for your name/email and sign in via VS Code or `gh auth login` (HTTPS passwords no longer work).
- Create your learning journal repository on GitHub, clone it to your Mac, add the starter `.gitignore`, add your first lines to `README.md`, and run `git status`, `git diff`, `git add`, `git commit`, and `git push`.

### Thursday: AI tools landscape & privacy (1 hour)

- Open free accounts on Claude, ChatGPT and Gemini (Copilot and Grok can wait).
- Read sections 1 and 5 of AI Tools, Model Tiers, Costs and Privacy (see 05_Developer_basics_guides.md): chat apps vs. APIs vs. coding CLIs (**Claude Code**, **OpenAI Codex CLI**, **Snowflake Cortex Code CLI**, **Antigravity**), why you type your own code in Weeks 1–6, and why company/customer data never goes into free chat plans.

### Friday: Model tiers, costs & open weights (1 hour)

- Read sections 2, 3 and 4 of AI Tools, Model Tiers, Costs and Privacy (see 05_Developer_basics_guides.md): Budget vs. Flagship vs. Peak tiers (**GPT-6 Luna vs. Sol**, **Claude Haiku vs. Sonnet/Opus**, **Gemini Flash vs. Pro**), input vs. output token pricing, prompt caching, Batch API, and open-weight/local models (**Ollama** + Llama/Qwen/DeepSeek/Sarvam).
- Skim section 6 (API/HTTP status codes `400`, `401`, `429`, `500`) so you know where to look when Week 4 starts.

### Saturday: Readiness check & first journal entry (2 hours)

- Confirm every item in "Ready for Week 1" below works smoothly without errors.
- Write your first entry in your GitHub learning journal: why you are taking this course and one real problem from your industry you would love AI to help with. Push it from Terminal.

## Ready for Week 1

- `python3 --version` prints 3.12 on your Mac and VS Code runs a `.py` file.
- You can edit a file locally and push it to GitHub using `git status`, `git diff`, `git add`, `git commit`, and `git push`.
- Your learning journal repository has a `.gitignore` and your first journal entry.
- Free accounts are ready on Claude, ChatGPT and Gemini.

Sunday: day off.


# Week 1: Set up and the big picture

Verify your setup, see the big picture of AI, compare assistants, and write your first Python programs.

## Learning goals

By Saturday, you can:

1. Verify Python 3.12, VS Code and your GitHub journal are working smoothly.
2. Explain how a model that learns from examples differs from a program someone wrote.
3. Explain what changes inside a model when it is trained.
4. Write and run small Python programs (Python for Everybody, chapters 1 to 3).

## Lecture

Slides: Week 1 deck (`Week1_Set_up_and_the_big_picture.pdf`). Go through it at the start of the week. Its main ideas and key notes:

- **Rules versus learning:** Start from what you already know. A stored procedure is rules written by a person. Machine learning turns that round: we give examples and the computer works out the rules.
- **A model is a big file of numbers:** There is no hidden database of answers inside a model. It is numbers, and the numbers were tuned by training.
- **Training is a loop:** Friday's flats exercise is this loop with two numbers. Real training is the same loop with billions of numbers and a computer doing the adjusting.
- **Five assistants, one idea:** By the end of the course you should be able to explain why their answers differ, and why that is normal.

## Readings and videos

- Andrej Karpathy, [Intro to Large Language Models](https://www.youtube.com/watch?v=zjkBMFhNj_g) (video, about 1 hour).
- [Python for Everybody](https://www.py4e.com/), chapters 1 to 3.
- If you skipped Week 0, skim the Developer basics guides (see 05_Developer_basics_guides.md) as needed.

## Day by day

### Monday: Verify setup & first Python (1.5 hours)

- Confirm `python3 --version` prints 3.12, VS Code runs `.py` files, and your GitHub learning journal is ready. (If you skipped Optional Week 0, complete Mac/VS Code/Git setup now using Terminal, VS Code and Markdown (see 05_Developer_basics_guides.md) and Git and GitHub (see 05_Developer_basics_guides.md); stop at 1.5 hours and carry over if needed.)
- Python for Everybody chapter 1: type and run the examples in VS Code.

### Tuesday: The big picture (1.5 hours)

- Watch Karpathy's Intro to Large Language Models (about 1 hour).
- While watching, write down every term you could not explain to a friend. You will cross them off over the course.

### Wednesday: Compare assistants & model landscape (1.5 hours)

- Ask Claude, ChatGPT and Gemini the same non-confidential question from your business work (never paste real company data into free chat) and note how their answers, speed and tone differ.
- Skim AI Tools, Model Tiers, Costs and Privacy (see 05_Developer_basics_guides.md) (sections 1–4) if you skipped Week 0, noting how hosted APIs differ from open-weight/local models like Ollama.

### Thursday: Python variables & expressions (1.5 hours)

- Python for Everybody chapter 2 (variables, expressions and statements). Type and run every example and complete the chapter exercises in VS Code.

### Friday: From rules to learning (1.5 hours)

- Read this week's slides on rules versus learning and on training.
- Exercise: in a spreadsheet, list 10 flats with size and price. Guess a line (`price = a × size + b`), measure the total error, change `a` and `b`, and measure again. Do this five times. That loop of guess, measure, adjust is what training is.

### Saturday: Python lab & journal (4 hours)

- Python for Everybody chapter 3 (conditionals and `try`/`except`). Type and run every example, and do the exercises at the end of the chapter.
- Finish anything left from the week and push your Python practice files to GitHub with a clean `.gitignore`.
- Journal: one page, in your own words, on "what is a model?"

## Due Saturday

- `python3 --version` prints 3.12 on your Mac and Python chapters 1–3 exercises are pushed to GitHub.
- A GitHub journal repository with an entry for each day.
- The flats spreadsheet with five rounds of guess, measure, adjust.

## Explain-it checks this week

From `04_Resources_and_checklist.md`: Machine learning, Training.

Sunday: day off.


# Week 2: How language models work

Tokens, next-token prediction, embeddings, attention, how assistants are made, and why they make things up. The week ends with your first talk.

## Learning goals

By Saturday, you can:

1. Explain tokens and why they drive cost and limits.
2. Explain how a model writes a whole answer one token at a time.
3. Explain embeddings and attention in plain words.
4. Explain how a text-predictor becomes an assistant, and why it sometimes makes things up.
5. Give a 10-minute talk on how a chat assistant answers a question, with no slides.

## Lecture

Slides: Week 2 deck (`Week2_How_language_models_work.pdf`). Go through it at the start of the week. Its main ideas and key notes:

- **Tokens:** Tokens are the unit of cost and of memory. Hindi and other Indian languages often take more tokens for the same meaning, so they cost more.
- **Next-token prediction:** That is all an LLM does. Everything else — being helpful, following instructions — comes from how it was trained.
- **Embeddings and attention:** A transformer is a stack of attention layers plus small networks. All five assistants are transformers.
- **From text-predictor to assistant:** The base model only continues text. Fine-tuning on conversations teaches it to answer. Feedback teaches it which answers people prefer.
- **Context window and temperature:** This explains why a chatbot forgets the start of a long chat, and why the same question gets different answers.
- **Why models make things up:** Giving the model the facts is the idea behind RAG in week 5.

## Readings and videos

- [Tiktokenizer](https://tiktokenizer.vercel.app/), to see text cut into tokens.
- 3Blue1Brown, [Transformers, the tech behind LLMs](https://www.3blue1brown.com/lessons/gpt), and [Attention in transformers](https://www.3blue1brown.com/lessons/attention) if time allows.
- Karpathy, [Deep Dive into LLMs like ChatGPT](https://www.youtube.com/watch?v=7xTGNNLPyMI). It runs over 3 hours: the first hour this week, the rest by week 4.
- Python for Everybody, chapters 4 and 5.

## Day by day

### Monday: Tokens and next-token prediction (1.5 hours)

- Read the slides on tokens and next-token prediction.
- Exercise: paste these into Tiktokenizer and count tokens: an English sentence, a SQL query, the same sentence in Hindi or another Indian language you read, a 7-digit number, and the word "strawberry". Note which cost more and why models struggle to count letters.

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

- Exercise, the DBA one: build a tiny language model in SQL. Save a few pages of any English text as `book.txt`. In Terminal, clean it to lowercase and one word per line so SQLite `.import` never trips on quotes or punctuation: `tr '[:upper:]' '[:lower:]' < book.txt | tr -cs 'a-z' '\n' | grep . > words.txt`. Open SQLite (built into macOS) with `sqlite3 words.db`. Run `CREATE TABLE words(w TEXT);` then `.import words.txt words`.
- Count word pairs with a self-join: `SELECT a.w, b.w AS next_w, COUNT(*) AS n FROM words a JOIN words b ON b.rowid = a.rowid + 1 GROUP BY 1, 2 ORDER BY n DESC;` To generate text, start with a word, pick its most common next word, and repeat. Notice how always picking the #1 word quickly gets stuck in a 2-word loop (like `in -> the -> in -> the`), while picking randomly among the top 3 to 5 next words breaks the loop — that is the exact idea behind **temperature**. This is a "bigram model". An LLM is the same idea with far more context and far better scoring.
- Finish Python chapter 5.
- Check 1 with Roshan: a 10-minute talk, no slides, titled "How a chat assistant answers a question". It must cover tokens, next-token prediction, training, the context window and hallucination.

## Due Saturday

- The bigram SQL and a few lines of generated text in your journal.
- The 10-minute talk, given to Roshan.

## Explain-it checks this week

From `04_Resources_and_checklist.md`: Token, Next-token prediction, Embedding, Attention and transformer, Pretraining and fine-tuning, Context window, Temperature, Hallucination.

## Check with Roshan

Check 1 with Roshan, 45 minutes: the 10-minute talk, then questions. Saturday, 8:30 AM in Minneapolis, 8:00 PM in India (7:00 PM after US DST starts on 14 March 2027).

Sunday: day off.


# Week 3: Prompting, testing and more Python

Write prompts that work, test them properly with evals, and count what they cost across model tiers. Python continues.

## Learning goals

By Saturday, you can:

1. Write a full prompt brief and show why it beats a one-line prompt.
2. Get output a program can use, such as JSON or a table.
3. Build a test set with known answers and score a prompt against it.
4. Estimate the monthly cost of an AI feature in rupees across budget and flagship model tiers.
5. Use strings, files, lists and dictionaries in Python (chapters 6 to 9).

## Lecture

Slides: Week 3 deck (`Week3_Prompting_testing_and_more_Python.pdf`). Go through it at the start of the week. Its main ideas and key notes:

- **What a good prompt holds:** The same as briefing a new colleague. The more the model has to guess, the more it guesses wrong.
- **Output a program can use:** Keeping data apart from instructions also matters for safety in week 6.
- **Evals: proof, not a feeling:** This is the habit that separates people who build AI apps that work from people who only demo them.
- **Counting cost and model tiers:** Output tokens usually cost ~5x more than input tokens. Prompt caching cuts repeated schema/system-prompt input costs by 90–95%, and Batch APIs cut offline job costs by 50%. Interviewers love this question.

## Readings and videos

- Anthropic's [interactive prompt engineering tutorial](https://github.com/anthropics/prompt-eng-interactive-tutorial), chapters 1 to 9. Read each chapter on GitHub and try its exercises in the free Claude chat; no API key is needed this way.
- The [Chinook sample database](https://github.com/lerocha/chinook-database), a music store with customers, invoices and tracks.
- Hamel Husain, "Your AI Product Needs Evals", on [hamel.dev](https://hamel.dev/).
- Python for Everybody, chapters 6 to 9.
- Reference guide: AI Tools, Model Tiers, Costs and Privacy (see 05_Developer_basics_guides.md) (sections 2 and 3).

## Day by day

### Monday: Prompting (1.5 hours)

- Prompt tutorial chapters 1 to 4.
- Exercise: take one real task from your business work, such as summarising a sample vendor contract. Write a one-line prompt, then a full brief. Compare the two answers in your journal.

### Tuesday: Structured output (1.5 hours)

- Prompt tutorial chapters 5 to 9.

### Wednesday: SQL from English (1.5 hours)

- Download Chinook and save the SQLite file as `chinook.db`. Dump its table definitions in Terminal with `sqlite3 chinook.db .schema`.
- Paste its schema into a chat and ask ten business questions in English. Run each SQL answer in SQLite and mark it right or wrong.

### Thursday: Evals and cost (1.5 hours)

- Turn the ten Chinook questions into a test sheet of 20, each with the correct result. Write the questions so they work whatever years the data covers, such as "the last full year in the data".
- Estimate the monthly cost, in rupees, of 1,000 questions a day — pricing input and output tokens separately on **both a budget model** (such as GPT-6 Luna or Claude Haiku) **and a flagship model** (such as GPT-6 Sol or Claude Sonnet), and note how prompt caching lowers repeated schema cost (see AI Tools, Model Tiers, Costs and Privacy (see 05_Developer_basics_guides.md)).
- Read Hamel Husain's "Your AI Product Needs Evals".

### Friday: Python (1.5 hours)

- Python for Everybody chapters 6 (strings) and 7 (files).

### Saturday: Python lab (4 hours)

- Chapters 8 (lists) and 9 (dictionaries).
- Exercise: rewrite one of your old SQL reports as a small Python program that reads a CSV and prints the same totals. Push it to GitHub (see the Git and GitHub guide (see 05_Developer_basics_guides.md) if pushing from Terminal for the first time).

## Due Saturday

- A 20-question test sheet with correct results.
- A cost estimate in rupees comparing a budget tier and a flagship tier, with the working shown.
- The CSV report program on GitHub.

## Explain-it checks this week

From `04_Resources_and_checklist.md`: Prompt, Structured output, Eval, Cost per call, Model tiers and caching.

Sunday: day off.


# Week 4: The first API call

Connect Python to AI APIs and build text_to_sql.py, measuring score, cost and speed across providers and model tiers.

## Learning goals

By Saturday, you can:

1. Use Python with SQLite.
2. Set up a project folder, virtual environment and .gitignore, and keep API keys safe.
3. Explain what an API call sends, what comes back, and how to read HTTP error codes (401, 429, 500).
4. Build text_to_sql.py and measure it against your test sheet.
5. Run the same script across providers (Claude and OpenAI) and tiers (budget vs. flagship), and compare score, cost and speed.

## Lecture

Slides: Week 4 deck (`Week4_The_first_API_call.pdf`). Go through it at the start of the week. Its main ideas and key notes:

- **What an API call holds:** Everything chat apps and coding CLIs do is built on calls like this. Know the key error codes: 401 (bad/missing key), 429 (rate limit or $0 credit), and 500 (provider blip — retry).
- **An API key is a password:** Automated bots scan public GitHub repos for keys within minutes.
- **How text_to_sql.py works:** This is the seed of the final app. In week 6 it grows into an agent.
- **Same script, two providers & tiers:** Same question, same schema, same 20 tests. Comparing a budget tier (Haiku / GPT-6 Luna) against a flagship tier (Sonnet / GPT-6 Sol) shows with data whether paying 20x more actually buys higher accuracy.

## Readings and videos

- Python for Everybody, the chapter on databases, with Python's [sqlite3 module](https://docs.python.org/3/library/sqlite3.html) as reference.
- The Claude [Get started](https://platform.claude.com/docs/en/get-started) page.
- The [OpenAI API quickstart](https://developers.openai.com/api/docs/quickstart), Python version.
- Optional: the [Gemini API quickstart](https://ai.google.dev/gemini-api/docs/quickstart).
- The rest of Karpathy's Deep Dive, if not finished.
- Reference guides: Python venv, `.env` and Debugging (see 05_Developer_basics_guides.md), Git and GitHub (see 05_Developer_basics_guides.md), and API status codes (see 05_Developer_basics_guides.md).

## Day by day

### Monday: Python with SQLite (1.5 hours)

- The databases chapter of Python for Everybody.
- Exercise: open `chinook.db` from Python, run five queries and print the results.

### Tuesday: Project folder and API keys (1.5 hours)

- Make a folder called `ai-sql`, copy `chinook.db` into it, and create a `.gitignore` right away listing `.venv/`, `.env`, `__pycache__/`, `.DS_Store`, and `*.db` (see the Git and GitHub guide (see 05_Developer_basics_guides.md)).
- In Terminal inside `ai-sql`, run `python3 -m venv .venv` and `source .venv/bin/activate`, then `pip install anthropic openai python-dotenv`. Remember: **every time you open a new Terminal window, run `source .venv/bin/activate` again** (look for `(.venv)` in the prompt), and select `.venv` as your Python interpreter in VS Code (see Python venv, `.env` and Debugging (see 05_Developer_basics_guides.md)).
- Create a Claude API key in the Claude Console, add about $5 (about ₹465) of credit, and set a monthly spending limit. Your card must allow international online payments; many Indian cards need this switched on in the bank's app.
- Create an OpenAI API key on the OpenAI platform the same way: about $5 of prepaid credit, auto recharge off, and a monthly budget.
- Create a file named `.env` inside `ai-sql` with `ANTHROPIC_API_KEY=...` and `OPENAI_API_KEY=...` (because `.env` is in `.gitignore`, Git will never commit it). Keep the API error codes table (see 05_Developer_basics_guides.md) handy in case a call returns `401` or `429`.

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

From `04_Resources_and_checklist.md`: API, Text-to-SQL, Choosing a model.

## Check with Roshan

Check 2 with Roshan, 45 minutes: the line-by-line walk-through of text_to_sql.py. Saturday, 8:30 AM in Minneapolis, 8:00 PM in India (7:00 PM after US DST starts on 14 March 2027).

Sunday: day off.
