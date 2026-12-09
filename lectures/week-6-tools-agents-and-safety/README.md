# Lecture 6: Tools, agents and safety

Give a model tools, learn how MCP standardises tool connections, build an agent on the music database, try to break it, and lock it down the way a DBA would.

## Learning goals

By Saturday, you can:

1. Explain tool use, the agent loop, and what MCP standardises.
2. Know when to use RAG, when an agent, and when neither.
3. Name the main safety risks for AI apps and how each could hit a database tool.
4. Build an agent with two tools that answers multi-step questions on Postgres.
5. Stop the agent from changing data, using the database itself.

## Lecture

Slides: [Week6_Tools_agents_and_safety.pdf](Week6_Tools_agents_and_safety.pdf). Go through them at the start of the week. The main ideas and key notes:

- **Tool use:** The model never touches the database directly. That is what makes it safe to build.
- **The agent loop:** Anthropic's Building effective agents says the same: start simple, add steps only when they pay off.
- **MCP: one plug for AI tools:** Once you have hand-wired tools in Python, MCP clicks immediately: it standardises how tools and schemas are exposed across clients (including coding CLIs like Claude Code and Cortex).
- **Three risks to know:** From the OWASP Top 10 for LLM applications.
- **The database is the real guard:** This is the point in the course where a DBA has a decisive edge.

## Readings and videos

- The tool use page in the Claude docs.
- Anthropic, [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents).
- [MCP](https://modelcontextprotocol.io/) introduction (optional deeper dive: DeepLearning.AI's [MCP: Build Rich-Context AI Apps with Anthropic](https://learn.deeplearning.ai/courses/mcp-build-rich-context-ai-apps-with-anthropic), about 2 hours; check whether it asks for a free trial).
- The [OWASP Top 10 for LLM applications](https://genai.owasp.org/llm-top-10/): prompt injection, sensitive information disclosure, excessive agency.
- Reference guide: [Supabase and Postgres Tips](../../guides/supabase-and-postgres.md).

Problem set: [Problem set 6](../../psets/pset6.md) · [Guides](../../guides/README.md) · [Schedule](../../schedule.md) · [Syllabus](../../syllabus.md)
