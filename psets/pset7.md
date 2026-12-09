# Problem set 7: Build the app

Do this after [Lecture 7](../lectures/week-7-build-the-app/README.md). Monday to Friday about 1.5 hours a day, Saturday about 4 hours.

## Day by day

### Monday: Design (1.5 hours)

- Write a one-page spec: who uses the app, 10 questions it must answer, and what it must never do.
- Expand your test sheet to 25 questions with known correct results. Make 5 of them need more than one query, like the country sales question from week 6. Add 2 that the data cannot answer.

### Tuesday: Harden database roles and logging (1.5 hours)

- Review your `app_reader` role from week 6 (`SELECT` only on Chinook tables, `default_transaction_read_only = on`, `statement_timeout = '5s'`).
- Create the `query_logs` table and a **second role, `app_logger`**, with `INSERT` only on `query_logs` (plus sequence usage). Do **not** mix `INSERT` onto `app_reader` — a role with `default_transaction_read_only = on` cannot insert rows, and splitting roles guarantees `app_reader` can never read other visitors' questions (see exact SQL in [Supabase and Postgres Tips](../guides/supabase-and-postgres.md)).
- Connect via the Session pooler as `app_reader.<project_ref>` and confirm that `DELETE`, `WITH x AS (DELETE ... RETURNING *) SELECT * FROM x`, and `SELECT * FROM query_logs` all fail at the database level.

### Wednesday: Build, part 1 (1.5 hours)

- `pip install streamlit`, then follow the Streamlit chat tutorial. `streamlit run app.py` opens the app in your Mac's browser (`Ctrl + C` in Terminal stops it).
- Bring in your agent from week 6, running `run_sql` with `app_reader`. Keep the loop in your own code.

### Thursday: Build, part 2 (1.5 hours)

- Add the 6-call limit, the SQL checks inside `run_sql`, and a panel under each answer that lists the steps.
- Use `try`/`except` to show friendly messages when the model fails, a query is refused or the limit is hit.
- Write each question, step count, SQL queries, token counts, cost in rupees and duration to `query_logs` using the `app_logger` connection.

### Friday: Voice with ElevenLabs, and frameworks (1.5 hours)

- Make a free ElevenLabs account and an API key. Run `pip install elevenlabs` and add `ELEVENLABS_API_KEY=...` to your `.env` file.
- Add a microphone button with `st.audio_input`. Send the recording to ElevenLabs speech to text (the Scribe model), and pass the text to your agent as the question.
- Turn a one or two sentence summary of the answer into speech with ElevenLabs text to speech, and play it with `st.audio`. Keep spoken answers short, because the free plan gives about 10,000 credits a month shared across speech features.
- The free plan is for non-commercial use and needs credit, so show "Voice by ElevenLabs" under the answer.
- 30 minutes: read the overview page of one agent framework. Journal what it would replace in your own loop and what it would add.

### Saturday: Test, lock down & try a coding CLI (4 hours)

- Write a short script that runs your 25-question test set, so you can rerun it after every change. For each question it records right or wrong, the number of steps and the cost.
- Fix the prompt, the tool descriptions or the checks for each failure. Record the score before and after.
- Run the 5 multi-step questions 3 times each. Check the 2 questions the data cannot answer.
- Verify that `WITH x AS (DELETE FROM invoice WHERE invoice_id = 1 RETURNING *) SELECT * FROM x` is blocked by `app_reader`, not only by app-level string checks.
- Protect your API bill: add a per-session cap **and** a global daily cap (checked via `query_logs`, or a simple demo passcode in the sidebar), since Streamlit's `st.session_state` resets whenever a visitor refreshes the browser.
- Repeat the week 6 attacks against the app, including the instruction planted in a customer's name (and restore the customer's name afterwards).
- Ask 3 of the test questions by voice, and check that the transcript, the answer and the spoken summary are right.
- Hands-on AI coding CLI (30–45 minutes): commit your working app first, then open your repo with **one** coding CLI or agentic IDE (**Claude Code**, **OpenAI Codex CLI**, **Snowflake Cortex Code CLI**, or **Antigravity** — check subscription vs. API billing first in [AI Tools, Model Tiers, Costs and Privacy](../guides/ai-tools-and-costs.md)). Ask it to review `app.py` for edge cases or suggest extra eval questions. Inspect every suggestion with `git diff` and keep only changes you can explain line by line.

## Due Saturday

- The app running on your Mac, with voice questions and spoken answers working, and test scores before and after recorded.

## Explain-it checks this week

From the [Explain-it checklist](../explain-it-checklist.md): Agent loop, Testing an agent, Voice AI, AI coding agents (CLIs).

Sunday: day off.
