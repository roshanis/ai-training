# Problem set 7: Build the app

Do this after [Lecture 7](../lectures/week-7-build-the-app/README.md). Monday to Friday about 1.5 hours a day, Saturday about 4 hours.

## Day by day

### Monday: Design (1.5 hours)

- Write a one-page spec: who uses the app, 10 questions it must answer, and what it must never do.
- Expand the test sheet to 25 questions with known correct results. Make 5 of them need more than one query, like the country sales question from week 6. Add 2 that the data cannot answer.

### Tuesday: The read-only role (1.5 hours)

- Create a database role for the app that can only SELECT from the Chinook tables, with read-only transactions and a statement timeout set on the role.
- Give it INSERT on the log table only, and keep the log table out of the app's allow-list so users cannot read other people's questions.
- Test that the role blocks a DELETE.

### Wednesday: Build, part 1 (1.5 hours)

- `pip install streamlit`, then follow the Streamlit chat tutorial. `streamlit run app.py` opens the app in the Mac's browser.
- Bring in the agent from week 6, using the new role. Keep the loop in his own code.

### Thursday: Build, part 2 (1.5 hours)

- Add the 6-call limit, the SQL checks inside run_sql, and a panel under each answer that lists the steps.
- Show friendly messages when the model fails, a query is refused or the limit is hit.
- Write each question, step, query, token count, cost and time to the log table.

### Friday: Voice with ElevenLabs, and frameworks (1.5 hours)

- Make a free ElevenLabs account and an API key. Run `pip install elevenlabs` and add `export ELEVENLABS_API_KEY="..."` to `~/.zshrc`.
- Add a microphone button with `st.audio_input`. Send the recording to ElevenLabs speech to text (the Scribe model), and pass the text to the agent as the question.
- Turn a one or two sentence summary of the answer into speech with ElevenLabs text to speech, and play it with `st.audio`. Keep spoken answers short, because the free plan gives about 10,000 characters of speech a month.
- The free plan is for non-commercial use and needs credit, so show "Voice by ElevenLabs" under the answer.
- 30 minutes: read the overview page of one agent framework. Journal what it would replace in his own loop and what it would add.

### Saturday: Test and lock down (4 hours)

- Write a short script that runs the 25-question test set, so he can rerun it after every change. For each question it records right or wrong, the number of steps and the cost.
- Fix the prompt, the tool descriptions or the checks for each failure. Record the score before and after.
- Run the 5 multi-step questions 3 times each. Check the 2 questions the data cannot answer.
- Check that a query such as `WITH x AS (DELETE ...) SELECT ...` is blocked by the role, not only by the app.
- Cap the number of questions per visitor, so strangers cannot run up his API bill.
- Repeat the week 6 attacks against the app, including the instruction planted in a customer's name.
- Ask 3 of the test questions by voice, and check that the transcript, the answer and the spoken summary are right.

## Due Saturday

- The app running on his Mac, with voice questions and spoken answers working, and test scores before and after recorded.

## Explain-it checks this week

From the [Explain-it checklist](../explain-it-checklist.md): Agent loop, Testing an agent, Voice AI.

Sunday: day off.
