# Final project: Ship it and speak about it

The last week puts everything together. Do this after [Lecture 8](../lectures/week-8-ship-it-and-speak-about-it/README.md). Passing means every item under "Done means" is true.

## Day by day

### Monday: Get ready to deploy (1.5 hours)

- A requirements.txt file listing streamlit, anthropic, elevenlabs and psycopg.
- A .gitignore file listing .venv, .env and .streamlit/secrets.toml.
- Push to GitHub, and check the API keys and database password are in no file and no commit.

### Tuesday: Deploy (1.5 hours)

- Deploy on Streamlit Community Cloud. Put the Claude and ElevenLabs API keys and the database password in Streamlit's secrets settings, never in the repository.
- In Supabase, use the Session pooler connection string, not the direct one. In Streamlit's deploy settings, pick Python 3.12 to match his Mac.
- Open the app on his phone and run five test questions, two of them by voice. The phone's browser will ask to use the microphone.

### Wednesday: README and demo video (1.5 hours)

- Write the README: what it does, how it is built, the test scores, cost per question in rupees, and known limits.
- Record a 3-minute demo video. On the Mac, QuickTime Player can record the screen (File, then New Screen Recording).

### Thursday: Risk and rules (1.5 hours)

- Read the NIST overview and skim MeitY's guidelines. Indian employers may also ask about the DPDP Act, India's data protection law.
- Be ready to explain three risks in plain words, each with the fix.

### Friday: Business case (1.5 hours)

- Write a one-page business case for an AI use case in an industry he knows.
- Rehearse it out loud in 5 minutes.

### Saturday: Final review with Roshan (4 hours)

- Demo the live app to Roshan, then take his questions for 10 minutes.
- Present the business case in 5 minutes, as if to a VP.
- Interview practice, with Roshan as hiring manager: "Explain RAG versus fine-tuning, and when you would pick each." "How would you stop a claims chatbot from making up policy terms?" "What would this app cost at 10,000 questions a day?" "Design a safe text-to-SQL tool for our finance team." "Tell me about a time your AI app gave a wrong answer and what you changed." "When would you use an agent instead of a single model call, and how do you stop it from looping or doing damage?"
- Afterwards: put the live link and demo video at the top of his LinkedIn profile, and write his first short post about what he built.

## Done means all of these are true

- The app is live at a public link and works on a phone.
- At least 22 of 25 test questions are right, and at least 4 of the 5 multi-step questions are right in all 3 runs. The scores are in the README.
- The app shows each step it took and stops after 6 tool calls.
- Voice questions and spoken answers work on the live app.
- No test attack could change or delete data.
- The API keys and database password appear nowhere in the repository or its history.
- He can explain every file in the repository.
- A 3-minute demo video and a one-page business case.

**Keeping it live.** Free Streamlit apps go to sleep after 12 hours with no visitors, and free Supabase projects pause after a week without use. Say so in the README, and open both the day before any interview, restoring the Supabase project if it has paused.

## Explain-it checks this week

From the [Explain-it checklist](../explain-it-checklist.md): RAG versus fine-tuning, AI business case, AI risk.

## Check with Roshan

Final review with Roshan, 90 minutes: demo, business case and interview practice. Saturday, 8:30 AM in Minneapolis, 8:00 PM in India.

Sunday: day off.
