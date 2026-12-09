# Lecture 4: The first API call

Connect Python to AI APIs and build text_to_sql.py, measuring score, cost and speed across providers and model tiers.

## Learning goals

By Saturday, you can:

1. Use Python with SQLite.
2. Set up a project folder, virtual environment and .gitignore, and keep API keys safe.
3. Explain what an API call sends, what comes back, and how to read HTTP error codes (401, 429, 500).
4. Build text_to_sql.py and measure it against your test sheet.
5. Run the same script across providers (Claude and OpenAI) and tiers (budget vs. flagship), and compare score, cost and speed.

## Lecture

Slides: [Week4_The_first_API_call.pdf](Week4_The_first_API_call.pdf). Go through them at the start of the week. The main ideas and key notes:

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
- Reference guides: [Python venv, `.env` and Debugging](../../guides/python-env-and-debugging.md), [Git and GitHub](../../guides/git-and-github.md), and [API status codes](../../guides/ai-tools-and-costs.md#6-decoding-api--http-errors-weeks-48).

Problem set: [Problem set 4](../../psets/pset4.md) · [Guides](../../guides/README.md) · [Schedule](../../schedule.md) · [Syllabus](../../syllabus.md)
