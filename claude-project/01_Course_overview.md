# AI Training Plan (AI 101)

An 8-week course (plus Optional Week 0 prep), Monday to Saturday, with Sundays off. The weekly plans, resources, developer basics guides and Explain-it checklist are in the other documents in this project. The lecture slides are PDFs, one per week.

## About this course

An 8-week course (plus an optional Week 0 setup prep) that starts with how large language models work and ends with an AI app built, tested and put online. Written for someone who knows databases and business well, has not coded in a while, and is new to Python. Built to work for anyone with a database, data or business background moving into applied AI. Experienced developers can skip Optional Week 0 and start directly on Week 1. Prashant is the first student; currency examples and office-hours times below are set for his cohort in India.

By the end you can explain AI in plain words to a business audience, build and test a small AI app, and talk about cost, risk and value the way an employer expects.

## Learning outcomes

By the end of week 8 you can:

1. Explain, without notes, how a large language model turns a question into an answer, and why it sometimes makes things up.
2. Write prompts that work, prove they work with an eval set, and pick model tiers and caching strategies to control cost.
3. Write Python that calls AI models across providers and tiers, a voice service and a database.
4. Build search by meaning (RAG) and a safe database agent on Postgres, and know how AI coding CLIs work under the hood.
5. Put a tested AI app online, keep secrets out of it, and stop it from changing data.
6. Present an AI business case, with value, cost and risk, to a non-technical audience.

## Format

- **Optional Week 0 (~7.5 hours, self-paced):** Mac Terminal, Python 3.12, VS Code, Git/GitHub (with `.gitignore`), and an overview of AI tools, model tiers, privacy and billing. Already comfortable with those? Skip straight to Week 1.
- **Core course:** 8 weeks, about 11.5 hours a week, 92 hours in all.
- **Weekly rhythm:** Monday to Friday, about 1.5 hours each evening. Saturday, about 4 hours, mostly for building. **Sunday is a day off.**
- **Each week has:** learning goals, a lecture deck (PDF), readings and videos, a plan for each day, a deliverable due on Saturday, and the concepts you must be able to explain.
- **Slack:** the hours leave room to catch up when a step runs long. If you have more time in a week, you can work ahead.
- **Journal:** each day you write a few lines in a learning journal on GitHub.
- **Developer basics:** quick cheat sheets for Terminal, VS Code, Git/GitHub, AI tools & model costs, Python `.venv`/`.env`, debugging and Postgres are in `05_Developer_basics_guides.md`.

## Schedule

| Week | Module | Deliverable due Saturday |
| --- | --- | --- |
| 0 (optional) | Prep and developer basics (optional) | Mac, Python 3.12, VS Code, Git/GitHub journal ready (skip if already set up) |
| 1 | Set up and the big picture | Setup verified, GitHub journal running, flats exercise & first Python |
| 2 | How language models work | A 10-minute talk on how a chat assistant answers a question |
| 3 | Prompting, testing and more Python | A 20-question test sheet and a two-tier cost estimate |
| 4 | The first API call | text_to_sql.py on GitHub, scored across providers & tiers |
| 5 | Search by meaning and RAG | A document Q&A tool that cites its sources |
| 6 | Tools, agents and safety | A database agent that cannot change data |
| 7 | Build the app | "Ask Your Data" working and tested on your Mac, with voice |
| 8 | Ship it and speak about it | A live app, a demo video and a one-page business case |

Each week is in `02_Weeks_0_to_4.md` or `03_Weeks_5_to_8.md`, and has its own PDF slide deck.

## Assessment

| Part | When | What counts as passing |
| --- | --- | --- |
| Weekly deliverable | Every Saturday | Done and on GitHub |
| Explain-it checks | The concepts listed in each week | Answered out loud, as `04_Resources_and_checklist.md` describes |
| Checks with Roshan | Saturdays of weeks 2, 4 and 6 | You talk through the work without notes |
| Final project | Week 8 | Every item in week 8's "Done means" list |

A week that slips is fine. Finish it before starting the next, rather than skipping ahead.

## Course policies

- **When you get stuck:** if one problem eats more than 30 minutes, stop, write down the exact error, and ask a chat assistant or Roshan. Setup problems are normal and are not a sign you are slow.
- **Code:** in weeks 1 to 6, use an AI assistant as a tutor to explain an error or idea, and type the code yourself so you build real Python muscle memory. In week 7 you try an AI coding CLI on your own repo while reviewing every diff. Every line you put on GitHub, you can explain.
- **Keys, passwords and company data** never go in code, on GitHub, or into free consumer chat apps.

## Office hours: checks with Roshan

Roshan acts as the instructor at four checks, all on Saturdays:

- End of weeks 2, 4 and 6: 45 minutes each.
- End of week 8: 90 minutes for the final review.

India is 11 hours 30 minutes ahead of Minneapolis until US daylight saving time starts on 14 March 2027 (when India becomes 10 hours 30 minutes ahead). Before 14 March 2027, Saturday at 8:30 AM in Minneapolis is Saturday at 8:00 PM in India; afterwards it is 7:00 PM in India.

## Assumptions

Change any of these and the pace changes.

- Optional Week 0 (~7.5 hours, self-paced) if you are new to Mac Terminal, VS Code, Git or Python setup; then about 11.5 hours a week for Weeks 1 to 8.
- You have a Mac and can install software on it.
- Costs below are shown in Indian rupees at about ₹93 to the US dollar (rate checked 7 December 2026); adjust if you are in another country.
- You know SQL and how databases work, but have not coded in a while and are new to Python.
- Courses are free. API calls should cost about ₹1,000 to ₹2,500 in total: about $5 of credit each for Claude and OpenAI, with ElevenLabs on its free plan. A paid chat plan is not needed.
- Someone outside tech, such as a family member or friend, hears your 2-minute explanations for the checklist (or you record voice memos and play them back).

## Why a DBA background helps

Much of the work in an AI app is moving and finding data. Finding the right facts to give a model is a search problem, much like a query. Postgres can now do this kind of search with pgvector. Turning questions into SQL is a common business use of AI. Access control, least-privilege roles and data quality matter for AI just as much as they do for databases.

## Working from India

These notes were checked on 7 December 2026. Prices and offers change, so check before paying.

**Chat apps.** The free plans of ChatGPT, Claude, Gemini, Copilot and Grok are enough for this course. If you want to pay for one:
- ChatGPT Go costs ₹399 a month and Plus ₹1,999, payable by UPI. OpenAI offered Go free for 12 months to users in India from 4 November 2025; check in the app whether that still applies.
- Jio users may be able to get Google AI Pro free for 18 months through the MyJio app. Check the app for whether it still applies to you.

**APIs.** India is on the supported list for the Claude, OpenAI and Gemini APIs. API credit is billed in US dollars, so your card must allow international online payments. The bank may add a foreign transaction fee, and GST may be added. ElevenLabs bills India in rupees and takes UPI if you ever upgrade. Its free plan is for non-commercial use and asks for a credit line in the app.

**Hosting.** Supabase and Streamlit Community Cloud have free plans that cover this course, so nothing is paid to put the app online.

**An Indian-built model to try.** [Sarvam AI](https://www.sarvam.ai/) offers APIs for Indian languages, with speech, translation and its own Sarvam 105B model, and a playground in the browser. After the course, ask the same question in Hindi to Sarvam and to Gemini and compare.
