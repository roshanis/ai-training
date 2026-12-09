# Lecture 3: Prompting, testing and more Python

Write prompts that work, test them properly with evals, and count what they cost across model tiers. Python continues.

## Learning goals

By Saturday, you can:

1. Write a full prompt brief and show why it beats a one-line prompt.
2. Get output a program can use, such as JSON or a table.
3. Build a test set with known answers and score a prompt against it.
4. Estimate the monthly cost of an AI feature in rupees across budget and flagship model tiers.
5. Use strings, files, lists and dictionaries in Python (chapters 6 to 9).

## Lecture

Slides: [Week3_Prompting_testing_and_more_Python.pdf](Week3_Prompting_testing_and_more_Python.pdf). Go through them at the start of the week. The main ideas and key notes:

- **What a good prompt holds:** The same as briefing a new colleague. The more the model has to guess, the more it guesses wrong.
- **Output a program can use:** Keeping data apart from instructions also matters for safety in week 6.
- **Evals: proof, not a feeling:** This is the habit that separates people who build AI apps that work from people who only demo them.
- **Counting cost and model tiers:** Output tokens usually cost ~5x more than input tokens. Prompt caching cuts repeated schema/system-prompt input costs by 90–95%, and Batch APIs cut offline job costs by 50%. Interviewers love this question.

## Readings and videos

- Anthropic's [interactive prompt engineering tutorial](https://github.com/anthropics/prompt-eng-interactive-tutorial), chapters 1 to 9. Read each chapter on GitHub and try its exercises in the free Claude chat; no API key is needed this way.
- The [Chinook sample database](https://github.com/lerocha/chinook-database), a music store with customers, invoices and tracks.
- Hamel Husain, "Your AI Product Needs Evals", on [hamel.dev](https://hamel.dev/).
- Python for Everybody, chapters 6 to 9.
- Reference guide: [AI Tools, Model Tiers, Costs and Privacy](../../guides/ai-tools-and-costs.md) (sections 2 and 3).

Problem set: [Problem set 3](../../psets/pset3.md) · [Guides](../../guides/README.md) · [Schedule](../../schedule.md) · [Syllabus](../../syllabus.md)
