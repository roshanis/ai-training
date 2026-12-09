# Problem set 3: Prompting, testing and more Python

Do this after [Lecture 3](../lectures/week-3-prompting-testing-and-more-python/README.md). Monday to Friday about 1.5 hours a day, Saturday about 4 hours.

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
- Estimate the monthly cost, in rupees, of 1,000 questions a day — pricing input and output tokens separately on **both a budget model** (such as GPT-6 Luna or Claude Haiku) **and a flagship model** (such as GPT-6 Sol or Claude Sonnet), and note how prompt caching lowers repeated schema cost (see [AI Tools, Model Tiers, Costs and Privacy](../guides/ai-tools-and-costs.md)).
- Read Hamel Husain's "Your AI Product Needs Evals".

### Friday: Python (1.5 hours)

- Python for Everybody chapters 6 (strings) and 7 (files).

### Saturday: Python lab (4 hours)

- Chapters 8 (lists) and 9 (dictionaries).
- Exercise: rewrite one of your old SQL reports as a small Python program that reads a CSV and prints the same totals. Push it to GitHub (see the [Git and GitHub guide](../guides/git-and-github.md) if pushing from Terminal for the first time).

## Due Saturday

- A 20-question test sheet with correct results.
- A cost estimate in rupees comparing a budget tier and a flagship tier, with the working shown.
- The CSV report program on GitHub.

## Explain-it checks this week

From the [Explain-it checklist](../explain-it-checklist.md): Prompt, Structured output, Eval, Cost per call, Model tiers and caching.

Sunday: day off.
