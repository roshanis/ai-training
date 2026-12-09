# Lecture 8: Ship it and speak about it

Put the app online, record a demo, write a business case, and practise for interviews.

## Learning goals

By Saturday, you can:

1. Deploy an AI app safely and keep it running on free plans.
2. Explain the three biggest risks of an AI app and the fix for each.
3. Present a business case to a VP with no technical background.
4. Answer common AI interview questions from your own project.

## Lecture

Slides: [Week8_Ship_it_and_speak_about_it.pdf](Week8_Ship_it_and_speak_about_it.pdf). Go through them at the start of the week. The main ideas and key notes:

- **Deploy checklist:** Streamlit Community Cloud cannot reach Supabase's IPv6-only direct address, so use the Session pooler URI. With the pooler, the username is `<role_name>.<project_ref>`.
- **Three risks, three fixes:** Tie each to NIST's AI Risk Management Framework, MeitY's India AI Governance Guidelines and the DPDP Act.
- **A business case on one page:** This is where business experience counts. Most engineers cannot do this well.
- **Where this points:** Be honest with yourself about this. One live app is a start, not a full portfolio.

## Readings and videos

- [Streamlit Community Cloud](https://streamlit.io/cloud).
- NIST's [AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework), the overview.
- MeitY's [India AI Governance Guidelines](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc2025115685601.pdf) (November 2025), skim.
- Reference guide: [Supabase and Postgres Tips](../../guides/supabase-and-postgres.md).

Problem set: [Final project](../../final-project/README.md) · [Guides](../../guides/README.md) · [Schedule](../../schedule.md) · [Syllabus](../../syllabus.md)
