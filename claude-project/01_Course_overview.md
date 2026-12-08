# AI Training Plan for Prashant

An 8-week course, Monday to Saturday, with Sundays off. The weekly plans, the resources and the Explain-it checklist are in the other documents in this project. The lecture slides are PDFs, one per week.

## About this course

This is an 8-week course that takes Prashant from the basics of how AI models work to an AI app he has built himself and put online. It is written for someone who knows databases and business well but has not coded in a while and does not know Python.

By the end he can explain AI in plain words to a business audience, build and test a small AI app, and talk about cost, risk and value the way an employer expects.

## Learning outcomes

By the end of week 8 Prashant can:

1. Explain, without notes, how a large language model turns a question into an answer, and why it sometimes makes things up.
2. Write prompts that work, and prove they work with a test set.
3. Write Python that calls AI models from two providers, a voice service and a database.
4. Build search by meaning (RAG) and a safe database agent on Postgres.
5. Put a tested AI app online, keep secrets out of it, and stop it from changing data.
6. Present an AI business case, with value, cost and risk, to a non-technical audience.

## Format

- **Length:** 8 weeks, about 11.5 hours a week, 92 hours in all.
- **Weekly rhythm:** Monday to Friday, about 1.5 hours each evening. Saturday, about 4 hours, mostly for building. **Sunday is a day off.**
- **Each week has:** learning goals, a lecture deck (PDF), readings and videos, a plan for each day, a deliverable due on Saturday, and the concepts he must be able to explain.
- **Slack:** the hours leave room to catch up when a step runs long. If he has more time in a week, he can work ahead.
- **Journal:** each day he writes a few lines in a learning journal on GitHub.

## Schedule

| Week | Module | Deliverable due Saturday |
| --- | --- | --- |
| 1 | Set up and the big picture | Mac set up, GitHub journal started, first Python |
| 2 | How language models work | A 10-minute talk on how a chat assistant answers a question |
| 3 | Prompting, testing and more Python | A 20-question test sheet and a cost estimate |
| 4 | The first API call | text_to_sql.py on GitHub, scored on Claude and OpenAI |
| 5 | Search by meaning and RAG | A document Q&A tool that cites its sources |
| 6 | Tools, agents and safety | A database agent that cannot change data |
| 7 | Build the app | "Ask Your Data" working and tested on his Mac, with voice |
| 8 | Ship it and speak about it | A live app, a demo video and a one-page business case |

Each week has its own tab under Weekly modules, and its own slide deck.

## How progress is judged

| Part | When | What counts as passing |
| --- | --- | --- |
| Weekly deliverable | Every Saturday | Done and on GitHub |
| Explain-it checks | The concepts listed in each week | Answered out loud, as the Explain-it checklist tab describes |
| Checks with Roshan | Saturdays of weeks 2, 4 and 6 | He talks through the work without notes |
| Final project | Week 8 | Every item in week 8's "Done means" list |

A week that slips is fine. He finishes it before starting the next, rather than skipping ahead.

## Course rules

- **When he gets stuck:** if one problem eats more than 30 minutes, he stops, writes down the exact error, and asks a chat assistant or Roshan. Setup problems are normal and are not a sign he is slow.
- **Code:** he may use an AI assistant as a tutor, to explain an error or an idea. He types the code himself. Every line he puts on GitHub, he can explain.
- **Keys and passwords** never go in code or on GitHub.

## Checks with Roshan

Roshan acts as the instructor at four checks, all on Saturdays:

- End of weeks 2, 4 and 6: 45 minutes each.
- End of week 8: 90 minutes for the final review.

India is 11 hours 30 minutes ahead of Minneapolis until US daylight time starts on 14 March 2027. Saturday at 8:30 AM in Minneapolis is Saturday at 8:00 PM in India.

## Assumptions

Change any of these and the pace changes.

- About 11.5 hours a week for 8 weeks, Monday to Saturday.
- He has a Mac and can install software on it.
- He lives in India. Costs are in rupees at about ₹93 to the US dollar (rate on 7 December 2026).
- He still knows SQL and how databases work, but has not coded in a while and does not know Python.
- Courses are free. API calls should cost about ₹1,000 to ₹2,500 in total: about $5 of credit each for Claude and OpenAI, with ElevenLabs on its free plan. A paid chat plan is not needed.
- Someone outside tech, such as a family member, hears his 2-minute explanations for the checklist.

## Why his DBA background helps

Much of the work in an AI app is moving and finding data. Finding the right facts to give a model is a search problem, much like a query. Postgres can now do this kind of search. Turning questions into SQL is a common business use of AI. Access control and data quality matter for AI just as they do for databases.

## Working from India

These notes were checked on 7 December 2026. Prices and offers change, so check before paying.

**Chat apps.** The free plans of ChatGPT, Claude, Gemini, Copilot and Grok are enough for this course. If he wants to pay for one:

- ChatGPT Go costs ₹399 a month and Plus ₹1,999, payable by UPI. OpenAI offered Go free for 12 months to users in India from 4 November 2025; check in the app whether that still applies.
- Jio users may be able to get Google AI Pro free for 18 months through the MyJio app. Check the app for whether it still applies to him.

**APIs.** India is on the supported list for the Claude, OpenAI and Gemini APIs. API credit is billed in US dollars, so his card must allow international online payments. The bank may add a foreign transaction fee, and GST may be added. ElevenLabs bills India in rupees and takes UPI if he ever upgrades. Its free plan is for non-commercial use and asks for a credit line in the app.

**Hosting.** Supabase and Streamlit Community Cloud have free plans that cover this course, so nothing is paid to put the app online.

**An Indian-built model to try.** [Sarvam AI](https://www.sarvam.ai/) offers APIs for Indian languages, with speech, translation and its own Sarvam 105B model, and a playground in the browser. After the course, ask the same question in Hindi to Sarvam and to Gemini and compare.
