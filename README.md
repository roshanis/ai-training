# AI 101: AI from First Principles

An 8-week course (plus an optional Week 0 setup prep) that starts with how large language models work and ends with an AI app built, tested and put online. Written for someone who knows databases and business well, has not coded in a while, and is new to Python.

**Instructor:** Roshan · **First student:** Prashant · **Format:** Optional Week 0 (~7.5 h) + 8 core weeks, Monday to Saturday, ~11.5 hours a week, Sundays off

## Course pages

- [Syllabus](syllabus.md): outcomes, format, assessment, policies, office hours and costs.
- [Schedule](schedule.md): what is due each Saturday (plus Optional Week 0 prep).
- [Developer basics guides](guides/README.md): cheat sheets for Terminal, VS Code, Git/GitHub, AI tools & model costs, Python `.venv`/`.env`, debugging and Supabase/Postgres.
- [Resources](resources.md): videos, courses, coding CLIs and blogs.
- [Explain-it checklist](explain-it-checklist.md): the 30 concepts to explain out loud.
- [Final project](final-project/README.md): ship "Ask Your Data" and present it.

## Lectures and problem sets

| Week | Lecture | Slides | Work |
| --- | --- | --- | --- |
| 0 (optional) | [Prep and developer basics (optional)](lectures/week-0-prep-and-developer-basics/README.md) | [Slides](lectures/week-0-prep-and-developer-basics/Week0_Prep_and_developer_basics.pdf) | [Problem set 0](psets/pset0.md) |
| 1 | [Set up and the big picture](lectures/week-1-set-up-and-the-big-picture/README.md) | [Slides](lectures/week-1-set-up-and-the-big-picture/Week1_Set_up_and_the_big_picture.pdf) | [Problem set 1](psets/pset1.md) |
| 2 | [How language models work](lectures/week-2-how-language-models-work/README.md) | [Slides](lectures/week-2-how-language-models-work/Week2_How_language_models_work.pdf) | [Problem set 2](psets/pset2.md) |
| 3 | [Prompting, testing and more Python](lectures/week-3-prompting-testing-and-more-python/README.md) | [Slides](lectures/week-3-prompting-testing-and-more-python/Week3_Prompting_testing_and_more_Python.pdf) | [Problem set 3](psets/pset3.md) |
| 4 | [The first API call](lectures/week-4-the-first-api-call/README.md) | [Slides](lectures/week-4-the-first-api-call/Week4_The_first_API_call.pdf) | [Problem set 4](psets/pset4.md) |
| 5 | [Search by meaning and RAG](lectures/week-5-search-by-meaning-and-rag/README.md) | [Slides](lectures/week-5-search-by-meaning-and-rag/Week5_Search_by_meaning_and_RAG.pdf) | [Problem set 5](psets/pset5.md) |
| 6 | [Tools, agents and safety](lectures/week-6-tools-agents-and-safety/README.md) | [Slides](lectures/week-6-tools-agents-and-safety/Week6_Tools_agents_and_safety.pdf) | [Problem set 6](psets/pset6.md) |
| 7 | [Build the app](lectures/week-7-build-the-app/README.md) | [Slides](lectures/week-7-build-the-app/Week7_Build_the_app.pdf) | [Problem set 7](psets/pset7.md) |
| 8 | [Ship it and speak about it](lectures/week-8-ship-it-and-speak-about-it/README.md) | [Slides](lectures/week-8-ship-it-and-speak-about-it/Week8_Ship_it_and_speak_about_it.pdf) | [Final project](final-project/README.md) |

## Repository layout

```
syllabus.md            outcomes, format, assessment, policies
schedule.md            week-by-week schedule and due dates
guides/                standalone cheat sheets for Terminal, VS Code, Git, AI tools/costs, Python and Postgres
lectures/              one folder per week (optional week 0 + weeks 1 to 8): notes, readings and slides (PDF)
psets/                 problem sets for optional week 0 and weeks 1 to 7, day by day
final-project/         week 8: deploy, demo, business case
resources.md           videos, courses, coding CLIs, blogs
explain-it-checklist.md
claude-project/        the course as text, with tutor instructions, for a Claude project
slides-source/         single source of truth (course.py) and build scripts for docs and slides
```
