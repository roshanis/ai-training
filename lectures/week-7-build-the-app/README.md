# Lecture 7: Build the app

Turn your agent into "Ask Your Data", a web app that can also listen and speak, test it thoroughly, and try a coding CLI on your own repo.

## Learning goals

By Saturday, you can:

1. Write a one-page spec for an AI app.
2. Separate read-only query access from audit logging using two Postgres roles.
3. Build a web app around your agent with Streamlit.
4. Test an agent properly, including repeated runs.
5. Add voice in and out with ElevenLabs.
6. Explain what an agent framework adds and use an AI coding CLI safely on your repo.

## Lecture

Slides: [Week7_Build_the_app.pdf](Week7_Build_the_app.pdf). Go through them at the start of the week. The main ideas and key notes:

- **"Ask Your Data": how it fits together:** The loop stops after 6 tool calls. If the model has no answer by then, the app says so instead of guessing.
- **Guards at two levels:** App checks are useful but can be fooled: a query like WITH x AS (DELETE ... RETURNING *) SELECT * FROM x passes an app check that allows SELECT/WITH queries. Splitting app_reader and app_logger lets app_reader enforce default_transaction_read_only = on without breaking log inserts.
- **Testing an agent:** Anthropic's Demystifying evals for AI agents explains why repeated runs matter.
- **Voice in, voice out:** st.audio_input records from the browser's microphone. Keep the spoken part to one or two sentences to save credits. The full answer and the steps stay on screen.
- **Frameworks & AI coding CLIs:** Running a coding CLI on an uncapped raw API key can burn $5 in one afternoon because agent loops resend large context on every turn — prefer a flat-rate subscription, free tier, or tight spend cap.

## Readings and videos

- Streamlit's [chat app tutorial](https://docs.streamlit.io/develop/tutorials/chat-and-llm-apps/build-conversational-apps).
- Anthropic, [Demystifying evals for AI agents](https://anthropic.com/engineering/demystifying-evals-for-ai-agents).
- The ElevenLabs [developer quickstart](https://elevenlabs.io/docs/eleven-api/quickstart) and its [speech to text guide](https://elevenlabs.io/docs/eleven-api/guides/cookbooks/speech-to-text).
- Streamlit's [st.audio_input](https://docs.streamlit.io/develop/api-reference/widgets/st.audio_input) page.
- The overview page of one framework: [OpenAI Agents SDK](https://openai.github.io/openai-agents-python), [Google ADK](https://adk.dev/), [Claude Agent SDK](https://code.claude.com/docs/en/agent-sdk/overview) or [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/).
- Reference guides: [Supabase and Postgres Tips](../../guides/supabase-and-postgres.md) and [AI Tools, Model Tiers, Costs and Privacy](../../guides/ai-tools-and-costs.md).

Problem set: [Problem set 7](../../psets/pset7.md) · [Guides](../../guides/README.md) · [Schedule](../../schedule.md) · [Syllabus](../../syllabus.md)
