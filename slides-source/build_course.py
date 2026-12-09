#!/usr/bin/env python3
"""Build every Markdown page, Claude Project doc, weeks.json, and lecture PDF
from the single source of truth in slides-source/course.py.

Usage:
    python3 slides-source/build_course.py            # build docs + weeks.json + PDFs
    python3 slides-source/build_course.py --no-pdf   # build docs + weeks.json only
"""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SLIDES_DIR = Path(__file__).resolve().parent
REPO_ROOT = SLIDES_DIR.parent

sys.path.insert(0, str(SLIDES_DIR))
import course  # noqa: E402

DEFAULT_DAY_HOURS = {
    "Monday": ("1.5 hours", "1.5 h"),
    "Tuesday": ("1.5 hours", "1.5 h"),
    "Wednesday": ("1.5 hours", "1.5 h"),
    "Thursday": ("1.5 hours", "1.5 h"),
    "Friday": ("1.5 hours", "1.5 h"),
    "Saturday": ("4 hours", "4 h"),
}

CHROME_CANDIDATES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "google-chrome",
    "chromium",
    "chromium-browser",
]


def day_hour_long(w: dict, day: str) -> str:
    custom = w.get("day_hours", {})
    if day in custom:
        return custom[day][0]
    return DEFAULT_DAY_HOURS[day][0]


def day_hour_short(w: dict, day: str) -> str:
    custom = w.get("day_hours", {})
    if day in custom:
        return custom[day][1]
    return DEFAULT_DAY_HOURS[day][1]


def week_label(w: dict) -> str:
    return "0 (optional)" if w.get("optional") else str(w["n"])


def resolve_guides(text: str, guides_prefix: str | None) -> str:
    """Resolve {GUIDES} placeholders for repo pages or strip link paths for Claude Project text."""
    if guides_prefix is not None:
        return text.replace("{GUIDES}", guides_prefix)
    return re.sub(
        r"\[([^\]]+)\]\(\{GUIDES\}/[^)]+\)",
        r"\1 (see 05_Developer_basics_guides.md)",
        text,
    )


def plain_slide_text(text: str) -> str:
    """Convert markdown links and inline code to plain text for slides."""
    text = resolve_guides(text, "guides")
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = text.replace("`", "").replace("**", "")
    return text


def validate_course() -> None:
    """Fail fast if course.py has any internal drift."""
    checklist_by_week: dict[int, list[str]] = {}
    for concept, _q, week_n in course.CHECKLIST:
        checklist_by_week.setdefault(week_n, []).append(concept)

    seen_weeks = set()
    for w in course.WEEKS:
        n = w["n"]
        seen_weeks.add(n)
        expected = checklist_by_week.get(n, [])
        if w["checks"] != expected:
            raise ValueError(
                f"Week {n} checks drift!\n"
                f"  WEEKS checks    = {w['checks']}\n"
                f"  CHECKLIST week  = {expected}"
            )
    extra_weeks = set(checklist_by_week.keys()) - seen_weeks
    if extra_weeks:
        raise ValueError(f"CHECKLIST references unknown weeks: {extra_weeks}")

    guide_pattern = re.compile(r"\{GUIDES\}/([a-zA-Z0-9._-]+)")
    for w in course.WEEKS:
        texts = list(w["readings"])
        for _day, _title, bullets in w["days"]:
            texts.extend(bullets)
        for t in texts:
            for match in guide_pattern.findall(t):
                target = REPO_ROOT / "guides" / match
                if not target.exists():
                    raise FileNotFoundError(f"Missing referenced guide: {target}")


def write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.rstrip() + "\n", encoding="utf-8")


# ---------------------------------------------------------------------------
# Markdown builders
# ---------------------------------------------------------------------------

def render_readme() -> str:
    c = course.COURSE
    rows = []
    for w in course.WEEKS:
        work_link = (
            "[Final project](final-project/README.md)"
            if w["n"] == 8
            else f"[Problem set {w['n']}](psets/pset{w['n']}.md)"
        )
        rows.append(
            f"| {week_label(w)} | [{w['title']}](lectures/{w['slug']}/README.md) "
            f"| [Slides](lectures/{w['slug']}/{w['pdf']}) | {work_link} |"
        )
    table = "\n".join(rows)
    return f"""# {c['title']}

{c['tagline']}

**Instructor:** {c['instructor']} · **First student:** {c['first_student']} · **Format:** {c['format_summary']}

## Course pages

- [Syllabus](syllabus.md): outcomes, format, assessment, policies, office hours and costs.
- [Schedule](schedule.md): what is due each Saturday (plus Optional Week 0 prep).
- [Developer basics guides](guides/README.md): cheat sheets for Terminal, VS Code, Git/GitHub, AI tools & model costs, Python `.venv`/`.env`, debugging and Supabase/Postgres.
- [Resources](resources.md): videos, courses, coding CLIs and blogs.
- [Explain-it checklist](explain-it-checklist.md): the {len(course.CHECKLIST)} concepts to explain out loud.
- [Final project](final-project/README.md): ship "Ask Your Data" and present it.

## Lectures and problem sets

| Week | Lecture | Slides | Work |
| --- | --- | --- | --- |
{table}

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
"""


def render_syllabus(for_claude_project: bool = False) -> str:
    c = course.COURSE
    title = "# AI Training Plan (AI 101)" if for_claude_project else "# Syllabus"
    intro = (
        "An 8-week course (plus Optional Week 0 prep), Monday to Saturday, with Sundays off. "
        "The weekly plans, resources, developer basics guides and Explain-it checklist are in the other documents in this project. "
        "The lecture slides are PDFs, one per week."
        if for_claude_project
        else f"**Instructor:** {c['instructor']}. **First student:** {c['first_student']}. **Length:** Optional Week 0 (~7.5 h) + 8 core weeks, Monday to Saturday, Sundays off."
    )
    outcomes = "\n".join(f"{i}. {o}" for i, o in enumerate(c["outcomes"], 1))
    sched_rows = "\n".join(
        f"| {week_label(w)} | {w['title']} | {w['schedule_deliverable']} |"
        for w in course.WEEKS
    )
    assumptions = "\n".join(f"- {a}" for a in c["assumptions"])
    india = "\n\n".join(c["working_from_india"])

    if for_claude_project:
        sched_footer = "Each week is in `02_Weeks_0_to_4.md` or `03_Weeks_5_to_8.md`, and has its own PDF slide deck."
        checklist_ref = "`04_Resources_and_checklist.md`"
        final_ref = "week 8's \"Done means\" list"
        guides_bullet = "- **Developer basics:** quick cheat sheets for Terminal, VS Code, Git/GitHub, AI tools & model costs, Python `.venv`/`.env`, debugging and Postgres are in `05_Developer_basics_guides.md`."
    else:
        sched_footer = "Each week has a lecture with slides and a problem set. See the [schedule](schedule.md)."
        checklist_ref = "the [Explain-it checklist](explain-it-checklist.md)"
        final_ref = "the [final project](final-project/README.md) \"Done means\" list"
        guides_bullet = "- **Developer basics:** open the [guides folder](guides/README.md) whenever you need a quick reference on Terminal, VS Code, Git/GitHub, AI tools & model costs, `.venv`/`.env`, debugging or Supabase/Postgres."

    return f"""{title}

{intro}

## About this course

{c['tagline']} {c['cohort_note']}

By the end you can explain AI in plain words to a business audience, build and test a small AI app, and talk about cost, risk and value the way an employer expects.

## Learning outcomes

By the end of week 8 you can:

{outcomes}

## Format

- **Optional Week 0 (~7.5 hours, self-paced):** Mac Terminal, Python 3.12, VS Code, Git/GitHub (with `.gitignore`), and an overview of AI tools, model tiers, privacy and billing. Already comfortable with those? Skip straight to Week 1.
- **Core course:** 8 weeks, about 11.5 hours a week, {c['hours_total']} hours in all.
- **Weekly rhythm:** Monday to Friday, about 1.5 hours each evening. Saturday, about 4 hours, mostly for building. **Sunday is a day off.**
- **Each week has:** learning goals, a lecture deck (PDF), readings and videos, a plan for each day, a deliverable due on Saturday, and the concepts you must be able to explain.
- **Slack:** the hours leave room to catch up when a step runs long. If you have more time in a week, you can work ahead.
- **Journal:** each day you write a few lines in a learning journal on GitHub.
{guides_bullet}

## Schedule

| Week | Module | Deliverable due Saturday |
| --- | --- | --- |
{sched_rows}

{sched_footer}

## Assessment

| Part | When | What counts as passing |
| --- | --- | --- |
| Weekly deliverable | Every Saturday | Done and on GitHub |
| Explain-it checks | The concepts listed in each week | Answered out loud, as {checklist_ref} describes |
| Checks with {c['instructor']} | Saturdays of weeks 2, 4 and 6 | You talk through the work without notes |
| Final project | Week 8 | Every item in {final_ref} |

A week that slips is fine. Finish it before starting the next, rather than skipping ahead.

## Course policies

- **When you get stuck:** if one problem eats more than 30 minutes, stop, write down the exact error, and ask a chat assistant or {c['instructor']}. Setup problems are normal and are not a sign you are slow.
- **Code:** in weeks 1 to 6, use an AI assistant as a tutor to explain an error or idea, and type the code yourself so you build real Python muscle memory. In week 7 you try an AI coding CLI on your own repo while reviewing every diff. Every line you put on GitHub, you can explain.
- **Keys, passwords and company data** never go in code, on GitHub, or into free consumer chat apps.

## Office hours: checks with {c['instructor']}

{c['instructor']} acts as the instructor at four checks, all on Saturdays:

- End of weeks 2, 4 and 6: 45 minutes each.
- End of week 8: 90 minutes for the final review.

{c['office_hours_note']}

## Assumptions

Change any of these and the pace changes.

{assumptions}

## Why a DBA background helps

{c['dba_advantage']}

## Working from India

{india}
"""


def render_schedule() -> str:
    c = course.COURSE
    rows = []
    for w in course.WEEKS:
        work_link = (
            "[Final project](final-project/README.md)"
            if w["n"] == 8
            else f"[Problem set {w['n']}](psets/pset{w['n']}.md)"
        )
        rows.append(
            f"| {week_label(w)} | [{w['title']}](lectures/{w['slug']}/README.md) "
            f"| [Slides](lectures/{w['slug']}/{w['pdf']}) | {work_link} | {w['schedule_deliverable']} |"
        )
    table = "\n".join(rows)
    return f"""# Schedule

Optional Week 0 (~7.5 hours, self-paced) gets your Mac, VS Code, Python 3.12, Git/GitHub and AI tools map ready — experienced developers can skip straight to Week 1. For Weeks 1 to 8: Monday to Friday, about 1.5 hours each evening; Saturday, about 4 hours; Sunday is a day off. Each week starts with the lecture slides and ends with the problem set due on Saturday.

| Week | Lecture | Slides | Work | Due Saturday |
| --- | --- | --- | --- | --- |
{table}

Checks with {c['instructor']} (office hours) are on the Saturdays of weeks 2, 4, 6 and 8: {c['office_slot']}
"""


def render_checklist() -> str:
    rows = "\n".join(
        f"| {concept} | {question} | {week_n} |"
        for concept, question, week_n in course.CHECKLIST
    )
    return f"""# Explain-it checklist

Tick a concept only after you have answered its question out loud, in under 2 minutes, with no notes, to someone outside tech, and given one business example and one way it fails. If the listener asks "what does that mean?" more than once, it stays unticked. If no listener is free, record it as a voice memo and play it back.

| Concept | Test question | Week |
| --- | --- | --- |
{rows}
"""


def render_lecture_readme(w: dict) -> str:
    goals = "\n".join(f"{i}. {o}" for i, o in enumerate(w["objectives"], 1))
    ideas_lines = []
    for idea in w["ideas"]:
        note = idea.get("notes", "").strip()
        if note:
            ideas_lines.append(f"- **{idea['title']}:** {note}")
        else:
            ideas_lines.append(f"- **{idea['title']}**")
    ideas_md = "\n".join(ideas_lines)
    readings_md = "\n".join(
        f"- {resolve_guides(r, '../../guides')}" for r in w["readings"]
    )
    pset_link = (
        "[Final project](../../final-project/README.md)"
        if w["n"] == 8
        else f"[Problem set {w['n']}](../../psets/pset{w['n']}.md)"
    )
    goal_lead = "Before Week 1 starts, you can:" if w.get("optional") else "By Saturday, you can:"
    return f"""# Lecture {w['n']}: {w['title']}

{w['summary']}

## Learning goals

{goal_lead}

{goals}

## Lecture

Slides: [{w['pdf']}]({w['pdf']}). Go through them at the start of the week. The main ideas and key notes:

{ideas_md}

## Readings and videos

{readings_md}

Problem set: {pset_link} · [Guides](../../guides/README.md) · [Schedule](../../schedule.md) · [Syllabus](../../syllabus.md)
"""


def render_day_blocks(w: dict, guides_prefix: str | None) -> str:
    code_blocks = w.get("code_blocks", {})
    parts = []
    for day_name, day_title, bullets in w["days"]:
        parts.append(f"### {day_name}: {day_title} ({day_hour_long(w, day_name)})\n")
        code = code_blocks.get(day_name)
        inserted_code = False
        bullet_lines = []
        for idx, b in enumerate(bullets):
            resolved = resolve_guides(b, guides_prefix)
            bullet_lines.append(f"- {resolved}")
            if code and not inserted_code and ("below" in b.lower() or idx == len(bullets) - 1):
                bullet_lines.append("")
                bullet_lines.append(code)
                bullet_lines.append("")
                inserted_code = True
        parts.append("\n".join(bullet_lines).rstrip() + "\n")
    return "\n".join(parts).rstrip()


def render_pset(w: dict) -> str:
    is_final = w["n"] == 8
    is_opt = bool(w.get("optional"))
    heading = f"# Final project: {w['title']}" if is_final else f"# Problem set {w['n']}: {w['title']}"
    if is_final:
        intro = f"The last week puts everything together. Do this after [Lecture 8](../lectures/{w['slug']}/README.md). Passing means every item under \"Done means\" is true."
    elif is_opt:
        intro = (
            f"Optional pre-work before Week 1 (about 7.5 hours, self-paced). "
            f"Experienced developers who already use macOS Terminal, VS Code, Python 3.12 and Git "
            f"can check \"Ready for Week 1\" below and skip straight to [Week 1](../lectures/week-1-set-up-and-the-big-picture/README.md). "
            f"Do this after [Lecture 0](../lectures/{w['slug']}/README.md)."
        )
    else:
        intro = f"Do this after [Lecture {w['n']}](../lectures/{w['slug']}/README.md). Monday to Friday about 1.5 hours a day, Saturday about 4 hours."

    days_md = render_day_blocks(w, "../guides")
    if is_final:
        due_heading = "## Done means all of these are true"
    elif is_opt:
        due_heading = "## Ready for Week 1"
    else:
        due_heading = "## Due Saturday"

    deliv_md = "\n".join(f"- {d}" for d in w["deliverable"])
    keep_live_md = f"\n\n**Keeping it live.** {w['keep_live']}" if w.get("keep_live") else ""

    checks_md = ""
    if w["checks"]:
        checks_str = ", ".join(w["checks"])
        checks_md = f"\n\n## Explain-it checks this week\n\nFrom the [Explain-it checklist](../explain-it-checklist.md): {checks_str}."

    office_md = ""
    if w.get("office"):
        office_md = (
            f"\n\n## Check with {course.COURSE['instructor']}\n\n"
            f"{w['office']} {course.COURSE['office_slot']}"
        )
    return f"""{heading}

{intro}

## Day by day

{days_md}

{due_heading}

{deliv_md}{keep_live_md}{checks_md}{office_md}

Sunday: day off.
"""


def render_claude_week(w: dict) -> str:
    goals = "\n".join(f"{i}. {o}" for i, o in enumerate(w["objectives"], 1))
    ideas_lines = []
    for idea in w["ideas"]:
        note = idea.get("notes", "").strip()
        if note:
            ideas_lines.append(f"- **{idea['title']}:** {note}")
        else:
            ideas_lines.append(f"- **{idea['title']}**")
    ideas_md = "\n".join(ideas_lines)
    readings_md = "\n".join(f"- {resolve_guides(r, None)}" for r in w["readings"])
    days_md = render_day_blocks(w, None)
    if w["n"] == 8:
        due_heading = "## Done means all of these are true"
    elif w.get("optional"):
        due_heading = "## Ready for Week 1"
    else:
        due_heading = "## Due Saturday"
    deliv_md = "\n".join(f"- {d}" for d in w["deliverable"])
    keep_live_md = f"\n\n**Keeping it live.** {w['keep_live']}" if w.get("keep_live") else ""
    checks_md = ""
    if w["checks"]:
        checks_str = ", ".join(w["checks"])
        checks_md = f"\n\n## Explain-it checks this week\n\nFrom `04_Resources_and_checklist.md`: {checks_str}."
    office_md = ""
    if w.get("office"):
        office_md = (
            f"\n\n## Check with {course.COURSE['instructor']}\n\n"
            f"{w['office']} {course.COURSE['office_slot']}"
        )
    goal_lead = "Before Week 1 starts, you can:" if w.get("optional") else "By Saturday, you can:"
    return f"""# Week {w['n']}: {w['title']}

{w['summary']}

## Learning goals

{goal_lead}

{goals}

## Lecture

Slides: Week {w['n']} deck (`{w['pdf']}`). Go through it at the start of the week. Its main ideas and key notes:

{ideas_md}

## Readings and videos

{readings_md}

## Day by day

{days_md}

{due_heading}

{deliv_md}{keep_live_md}{checks_md}{office_md}

Sunday: day off.
"""


def render_claude_guides_bundle() -> str:
    guide_files = [
        "terminal-and-vscode.md",
        "git-and-github.md",
        "ai-tools-and-costs.md",
        "python-env-and-debugging.md",
        "supabase-and-postgres.md",
    ]
    sections = [
        "# Developer Basics Guides\n\n"
        "Bundled cheat sheets for Terminal, VS Code, Markdown, Git/GitHub, AI tools & model costs, Python `.venv`/`.env`, debugging and Supabase/Postgres."
    ]
    for fname in guide_files:
        raw = (REPO_ROOT / "guides" / fname).read_text(encoding="utf-8").strip()
        lines = [ln for ln in raw.splitlines() if not ln.startswith("Back to:")]
        demoted = [("#" + ln if ln.startswith("#") else ln) for ln in lines]
        sections.append("\n".join(demoted).strip())
    return "\n\n---\n\n".join(sections)


# ---------------------------------------------------------------------------
# Slide HTML -> PDF renderer (pixel-clean 16:9 decks matching build_decks.js)
# ---------------------------------------------------------------------------

SLIDE_CSS = """
@page {
  size: 10in 5.625in;
  margin: 0;
}
* {
  box-sizing: border-box;
  -webkit-print-color-adjust: exact;
  print-color-adjust: exact;
}
html, body {
  margin: 0;
  padding: 0;
  font-family: "Inter", -apple-system, BlinkMacSystemFont, "Helvetica Neue", Arial, sans-serif;
  color: #1B2A41;
  background: #FFFFFF;
}
.slide {
  width: 10in;
  height: 5.625in;
  position: relative;
  overflow: hidden;
  page-break-after: always;
  break-after: page;
}
.slide:last-child {
  page-break-after: auto;
  break-after: auto;
}
.slide-dark {
  background: #1B2A41;
  color: #FFFFFF;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0.65in 0.6in;
}
.dark-left {
  width: 6.45in;
}
.dark-eyebrow {
  font-size: 13pt;
  font-weight: 700;
  letter-spacing: 3pt;
  color: #E8891C;
  text-transform: uppercase;
  margin-bottom: 0.22in;
}
.dark-title {
  font-size: 33pt;
  font-weight: 700;
  line-height: 1.15;
  color: #FFFFFF;
  margin: 0 0 0.22in 0;
}
.dark-body {
  font-size: 15.5pt;
  line-height: 1.44;
  color: #D8E0E8;
  margin: 0;
}
.big-circle {
  width: 2.0in;
  height: 2.0in;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 72pt;
  font-weight: 700;
  color: #FFFFFF;
  flex-shrink: 0;
}
.bg-amber { background: #E8891C; }
.bg-teal  { background: #2A9D8F; }

.slide-content {
  background: #FFFFFF;
  padding: 0.36in 0.5in 0.52in 0.5in;
  display: flex;
  flex-direction: column;
}
.slide-header {
  font-size: 25pt;
  font-weight: 700;
  color: #1B2A41;
  line-height: 1.2;
  margin: 0 0 0.24in 0;
}
.slide-body {
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: flex-start;
}
.slide-footer {
  position: absolute;
  left: 0.5in;
  right: 0.5in;
  bottom: 0.2in;
  display: flex;
  justify-content: space-between;
  font-size: 10pt;
  color: #5C6B7A;
}

.badge {
  border-radius: 50%;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-weight: 700;
  color: #FFFFFF;
  flex-shrink: 0;
}

.goals-list {
  display: flex;
  flex-direction: column;
  gap: 0.16in;
  margin-top: 0.04in;
}
.goals-list.compact {
  gap: 0.11in;
}
.goal-row {
  display: flex;
  align-items: center;
  gap: 0.22in;
}
.goal-badge {
  width: 0.44in;
  height: 0.44in;
  font-size: 14pt;
  background: #E8891C;
}
.goal-text {
  font-size: 15.5pt;
  line-height: 1.32;
  color: #1B2A41;
}
.goals-list.compact .goal-text {
  font-size: 14.2pt;
}

.card-layout {
  display: flex;
  gap: 0.4in;
  height: 3.65in;
}
.card-main {
  flex: 1;
  font-size: 19.5pt;
  line-height: 1.42;
  color: #1B2A41;
}
.card-side {
  width: 3.35in;
  background: #F4F6F8;
  border-radius: 12px;
  padding: 0.24in;
  display: flex;
  flex-direction: column;
  gap: 0.16in;
}
.side-head {
  display: flex;
  align-items: center;
  gap: 0.14in;
}
.side-badge {
  width: 0.48in;
  height: 0.48in;
  font-size: 11.5pt;
  background: #2A9D8F;
}
.side-title {
  font-size: 14pt;
  font-weight: 700;
  color: #2A9D8F;
}
.side-text {
  font-size: 16pt;
  line-height: 1.42;
  color: #1B2A41;
}

.compare-layout {
  display: flex;
  gap: 0.3in;
  height: 3.55in;
}
.compare-col {
  flex: 1;
  background: #F4F6F8;
  border-radius: 12px;
  padding: 0.24in 0.26in;
  display: flex;
  flex-direction: column;
  gap: 0.18in;
}
.compare-head {
  display: flex;
  align-items: center;
  gap: 0.16in;
}
.compare-badge {
  width: 0.52in;
  height: 0.52in;
  font-size: 15pt;
}
.compare-title {
  font-size: 17.5pt;
  font-weight: 700;
  line-height: 1.2;
}
.text-amber { color: #E8891C; }
.text-teal  { color: #2A9D8F; }
.compare-text {
  font-size: 15.5pt;
  line-height: 1.4;
  color: #1B2A41;
}

.flow-wrap {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  height: 3.7in;
  padding-top: 0.08in;
}
.flow-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.08in;
}
.flow-step {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 0.16in;
}
.flow-badge {
  width: 0.48in;
  height: 0.48in;
  font-size: 14pt;
  background: #E8891C;
}
.flow-box {
  width: 100%;
  height: 1.65in;
  background: #F4F6F8;
  border: 1.5px solid #D7E9E6;
  border-radius: 10px;
  padding: 0.12in;
  display: flex;
  align-items: center;
  justify-content: center;
  text-align: center;
  line-height: 1.3;
  color: #1B2A41;
  overflow-wrap: break-word;
}
.flow-arrow {
  color: #2A9D8F;
  font-size: 18pt;
  font-weight: 700;
  margin-top: 0.62in;
  flex-shrink: 0;
}
.flow-caption {
  font-size: 15pt;
  font-style: italic;
  color: #5C6B7A;
  text-align: center;
  line-height: 1.38;
  padding: 0 0.25in;
}

.week-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 0.2in;
}
.day-tile {
  height: 1.62in;
  background: #F4F6F8;
  border: 1px solid #F4F6F8;
  border-radius: 10px;
  padding: 0.16in 0.2in;
  display: flex;
  flex-direction: column;
  gap: 0.12in;
}
.day-tile.sat {
  background: #F6D7B0;
  border-color: #E8891C;
}
.day-top {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
}
.day-name {
  font-size: 14.5pt;
  font-weight: 700;
  color: #1B2A41;
}
.day-hours {
  font-size: 12.5pt;
  font-weight: 700;
  color: #2A9D8F;
}
.day-tile.sat .day-hours {
  color: #B8650A;
}
.day-topic {
  font-size: 13.5pt;
  line-height: 1.35;
  color: #1B2A41;
}
.sunday-note {
  margin-top: 0.14in;
  font-size: 11.5pt;
  font-style: italic;
  color: #5C6B7A;
}

.due-layout {
  display: flex;
  gap: 0.35in;
  height: 3.75in;
}
.due-left {
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}
.due-list {
  margin: 0;
  padding-left: 0.24in;
  color: #1B2A41;
}
.due-list li {
  margin-bottom: 0.08in;
  line-height: 1.35;
}
.office-box {
  background: #FFF6EB;
  border-left: 4px solid #E8891C;
  border-radius: 6px;
  padding: 0.11in 0.15in;
  font-size: 11.5pt;
  line-height: 1.35;
  color: #1B2A41;
  margin-top: 0.12in;
}
.office-box strong {
  color: #B8650A;
}
.checks-list {
  margin: 0;
  padding-left: 0.22in;
  color: #1B2A41;
}
.checks-list li {
  margin-bottom: 0.05in;
  line-height: 1.32;
}
"""


def esc(s: str) -> str:
    return html.escape(plain_slide_text(s))


def render_week_html(w: dict, next_w: dict | None) -> str:
    footer_left = f"Week {w['n']}: {esc(w['title'])}"
    slides: list[str] = []

    def add_content_slide(title: str, body_html: str) -> None:
        num = len(slides) + 1
        slides.append(
            f"""<section class="slide slide-content">
  <h2 class="slide-header">{esc(title)}</h2>
  <div class="slide-body">{body_html}</div>
  <div class="slide-footer"><span>{footer_left}</span><span>{num}</span></div>
</section>"""
        )

    # 1. Dark Title slide
    eyebrow = "Optional Week 0" if w.get("optional") else f"Week {w['n']} of 8"
    slides.append(
        f"""<section class="slide slide-dark">
  <div class="dark-left">
    <div class="dark-eyebrow">{eyebrow}</div>
    <h1 class="dark-title">{esc(w['title'])}</h1>
    <p class="dark-body">{esc(w['summary'])}</p>
  </div>
  <div class="big-circle bg-amber">{w['n']}</div>
</section>"""
    )

    # 2. Goals slide
    compact = " compact" if len(w["objectives"]) >= 6 else ""
    goal_rows = "".join(
        f'<div class="goal-row"><div class="badge goal-badge">{i}</div>'
        f'<div class="goal-text">{esc(o)}</div></div>'
        for i, o in enumerate(w["objectives"], 1)
    )
    goal_title = "Before Week 1 starts, you can" if w.get("optional") else "By Saturday, you can"
    add_content_slide(goal_title, f'<div class="goals-list{compact}">{goal_rows}</div>')

    # 3. Idea slides
    for idea in w["ideas"]:
        kind = idea["kind"]
        if kind == "card":
            body = f"""<div class="card-layout">
  <div class="card-main">{esc(idea['text'])}</div>
  <div class="card-side">
    <div class="side-head">
      <div class="badge side-badge">e.g.</div>
      <div class="side-title">Example</div>
    </div>
    <div class="side-text">{esc(idea.get('example', ''))}</div>
  </div>
</div>"""
        elif kind == "compare":
            left_t, left_b = idea["left"]
            right_t, right_b = idea["right"]
            body = f"""<div class="compare-layout">
  <div class="compare-col">
    <div class="compare-head">
      <div class="badge compare-badge bg-amber">A</div>
      <div class="compare-title text-amber">{esc(left_t)}</div>
    </div>
    <div class="compare-text">{esc(left_b)}</div>
  </div>
  <div class="compare-col">
    <div class="compare-head">
      <div class="badge compare-badge bg-teal">B</div>
      <div class="compare-title text-teal">{esc(right_t)}</div>
    </div>
    <div class="compare-text">{esc(right_b)}</div>
  </div>
</div>"""
        elif kind == "flow":
            steps = idea["steps"]
            m = len(steps)
            fs = 12 if m >= 6 else (12.5 if m == 5 else (14 if m == 4 else 14.5))
            step_parts = []
            for i, st in enumerate(steps, 1):
                step_parts.append(
                    f'<div class="flow-step">'
                    f'<div class="badge flow-badge">{i}</div>'
                    f'<div class="flow-box" style="font-size:{fs}pt">{esc(st)}</div>'
                    f'</div>'
                )
                if i < m:
                    step_parts.append('<div class="flow-arrow">&#8594;</div>')
            body = f"""<div class="flow-wrap">
  <div class="flow-row">{''.join(step_parts)}</div>
  <div class="flow-caption">{esc(idea['caption'])}</div>
</div>"""
        else:
            raise ValueError(f"Unknown idea kind: {kind}")
        add_content_slide(idea["title"], body)

    # 4. Week at a glance
    tiles = []
    for day_name, day_title, _bullets in w["days"]:
        sat_cls = " sat" if day_name == "Saturday" else ""
        tiles.append(
            f'<div class="day-tile{sat_cls}">'
            f'<div class="day-top"><span class="day-name">{esc(day_name)}</span>'
            f'<span class="day-hours">{day_hour_short(w, day_name)}</span></div>'
            f'<div class="day-topic">{esc(day_title)}</div>'
            f'</div>'
        )
    footer_note = "Self-paced (~7.5 hours total). Sunday: day off." if w.get("optional") else "Sunday: day off."
    add_content_slide(
        "The week at a glance",
        f'<div class="week-grid">{"".join(tiles)}</div>'
        f'<div class="sunday-note">{footer_note}</div>',
    )

    # 5. Deliverable + Checks (or Skip Week 0 panel)
    deliv_fs = 11.5 if len(w["deliverable"]) > 4 else 14
    deliv_items = "".join(f"<li>{esc(item)}</li>" for item in w["deliverable"])
    office_html = ""
    if w.get("office"):
        office_html = (
            f'<div class="office-box"><strong>Saturday check-in:</strong> '
            f'{esc(w["office"])}</div>'
        )

    if w["checks"]:
        checks_fs = 11.5 if len(w["checks"]) > 5 else 13.5
        check_items = "".join(f"<li>{esc(ch)}</li>" for ch in w["checks"])
        right_panel = f"""<div class="card-side">
    <div class="side-head">
      <div class="badge side-badge" style="font-size:15pt">?</div>
      <div class="side-title">Explain out loud</div>
    </div>
    <ul class="checks-list" style="font-size:{checks_fs}pt">{check_items}</ul>
  </div>"""
    else:
        skip_items = "".join(
            f"<li>{esc(t)}</li>"
            for t in [
                "Python 3.12 and VS Code already work on your Mac",
                "You already use git status, diff, commit and push with .gitignore",
                "You know chat vs. API vs. coding CLI billing and privacy basics",
            ]
        )
        right_panel = f"""<div class="card-side">
    <div class="side-head">
      <div class="badge side-badge" style="font-size:15pt">&#10003;</div>
      <div class="side-title">Skip Week 0 if...</div>
    </div>
    <ul class="checks-list" style="font-size:13pt">{skip_items}</ul>
  </div>"""

    due_title = "Done means" if w["n"] == 8 else ("Ready for Week 1" if w.get("optional") else "Due Saturday")
    add_content_slide(
        due_title,
        f"""<div class="due-layout">
  <div class="due-left">
    <ul class="due-list" style="font-size:{deliv_fs}pt">{deliv_items}</ul>
    {office_html}
  </div>
  {right_panel}
</div>""",
    )

    # 6. Close slide
    if next_w:
        slides.append(
            f"""<section class="slide slide-dark">
  <div class="dark-left">
    <div class="dark-eyebrow">Next week</div>
    <h1 class="dark-title">Week {next_w['n']}: {esc(next_w['title'])}</h1>
    <p class="dark-body">{esc(next_w['summary'])} Sunday is a day off.</p>
  </div>
  <div class="big-circle bg-teal">{next_w['n']}</div>
</section>"""
        )
    else:
        slides.append(
            """<section class="slide slide-dark">
  <div class="dark-left">
    <div class="dark-eyebrow">Course complete</div>
    <h1 class="dark-title">You built it. Now keep it live.</h1>
    <p class="dark-body">Open the app and the database the day before any interview. The Resources page lists what to learn next.</p>
  </div>
  <div class="big-circle bg-teal">8</div>
</section>"""
        )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<title>Week {w['n']}: {esc(w['title'])}</title>
<style>{SLIDE_CSS}</style>
</head>
<body>
{"".join(slides)}
</body>
</html>
"""


def find_chrome() -> str | None:
    for cand in CHROME_CANDIDATES:
        if os.path.isabs(cand):
            if os.path.exists(cand):
                return cand
        else:
            found = shutil.which(cand)
            if found:
                return found
    return None


def build_pdfs() -> None:
    chrome = find_chrome()
    if not chrome:
        print("WARNING: Chrome/Chromium not found; skipping PDF rendering.", file=sys.stderr)
        print("         You can still build PPTX decks via `node slides-source/build_decks.js`.", file=sys.stderr)
        return

    with tempfile.TemporaryDirectory(prefix="ai101-pdf-") as tmpdir:
        tmp = Path(tmpdir)
        profile_dir = tmp / "chrome-profile"
        for i, w in enumerate(course.WEEKS):
            next_w = course.WEEKS[i + 1] if i + 1 < len(course.WEEKS) else None
            html_path = tmp / f"week{w['n']}.html"
            html_path.write_text(render_week_html(w, next_w), encoding="utf-8")
            pdf_out = REPO_ROOT / "lectures" / w["slug"] / w["pdf"]
            pdf_out.parent.mkdir(parents=True, exist_ok=True)
            cmd = [
                chrome,
                "--headless=new",
                "--disable-gpu",
                "--no-sandbox",
                f"--user-data-dir={profile_dir}",
                "--no-pdf-header-footer",
                f"--print-to-pdf={pdf_out}",
                html_path.as_uri(),
            ]
            res = subprocess.run(cmd, capture_output=True, text=True)
            if res.returncode != 0 or not pdf_out.exists():
                raise RuntimeError(
                    f"Chrome failed to render {pdf_out.name}:\n{res.stderr}"
                )
            print(f"Built PDF: {pdf_out.relative_to(REPO_ROOT)} ({pdf_out.stat().st_size:,} bytes)")


def export_weeks_json() -> None:
    keys = [
        "n", "optional", "slug", "pdf", "title", "summary", "day_hours",
        "objectives", "ideas", "days", "deliverable", "checks", "office",
    ]
    payload = [{k: w.get(k) for k in keys} for w in course.WEEKS]
    out = SLIDES_DIR / "weeks.json"
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote:     {out.relative_to(REPO_ROOT)}")


def build_markdown() -> None:
    # Top-level docs
    write_text(REPO_ROOT / "README.md", render_readme())
    write_text(REPO_ROOT / "syllabus.md", render_syllabus(for_claude_project=False))
    write_text(REPO_ROOT / "schedule.md", render_schedule())
    write_text(REPO_ROOT / "resources.md", course.RESOURCES_MD)
    write_text(REPO_ROOT / "explain-it-checklist.md", render_checklist())

    # Weekly lecture READMEs + problem sets / final project
    for w in course.WEEKS:
        write_text(REPO_ROOT / "lectures" / w["slug"] / "README.md", render_lecture_readme(w))
        if w["n"] == 8:
            write_text(REPO_ROOT / "final-project" / "README.md", render_pset(w))
        else:
            write_text(REPO_ROOT / "psets" / f"pset{w['n']}.md", render_pset(w))

    # Claude Project text bundle (remove stale 02_Weeks_1_to_4.md if present)
    stale_w1_4 = REPO_ROOT / "claude-project" / "02_Weeks_1_to_4.md"
    if stale_w1_4.exists():
        stale_w1_4.unlink()

    weeks_0_to_4 = [w for w in course.WEEKS if w["n"] <= 4]
    weeks_5_to_8 = [w for w in course.WEEKS if w["n"] >= 5]

    write_text(REPO_ROOT / "claude-project" / "01_Course_overview.md", render_syllabus(for_claude_project=True))
    write_text(
        REPO_ROOT / "claude-project" / "02_Weeks_0_to_4.md",
        "\n\n".join(render_claude_week(w) for w in weeks_0_to_4),
    )
    write_text(
        REPO_ROOT / "claude-project" / "03_Weeks_5_to_8.md",
        "\n\n".join(render_claude_week(w) for w in weeks_5_to_8),
    )
    write_text(
        REPO_ROOT / "claude-project" / "04_Resources_and_checklist.md",
        course.RESOURCES_MD.strip() + "\n\n\n" + render_checklist(),
    )
    write_text(
        REPO_ROOT / "claude-project" / "05_Developer_basics_guides.md",
        render_claude_guides_bundle(),
    )
    print("Built all Markdown pages and claude-project/ bundles.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Build AI 101 docs and slide PDFs from course.py.")
    parser.add_argument("--no-pdf", action="store_true", help="Skip PDF rendering.")
    args = parser.parse_args()

    validate_course()
    build_markdown()
    export_weeks_json()
    if not args.no_pdf:
        build_pdfs()


if __name__ == "__main__":
    main()
