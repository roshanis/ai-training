# Problem set 2: How language models work

Do this after [Lecture 2](../lectures/week-2-how-language-models-work/README.md). Monday to Friday about 1.5 hours a day, Saturday about 4 hours.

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

From the [Explain-it checklist](../explain-it-checklist.md): Token, Next-token prediction, Embedding, Attention and transformer, Pretraining and fine-tuning, Context window, Temperature, Hallucination.

## Check with Roshan

Check 1 with Roshan, 45 minutes: the 10-minute talk, then questions. Saturday, 8:30 AM in Minneapolis, 8:00 PM in India (7:00 PM after US DST starts on 14 March 2027).

Sunday: day off.
