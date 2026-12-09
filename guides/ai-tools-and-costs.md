# AI Tools, Model Tiers, Costs and Privacy

A practical map of the AI tools you will hear about in 2026, why models differ 20×–40× in price, how to read API errors, and how to handle data safely.

---

## 1. Three ways people use AI

| Mode | Examples | How you pay | Best for | When in this course |
| --- | --- | --- | --- | --- |
| **Chat apps** | ChatGPT, Claude, Gemini, Copilot, Grok | Free tier or flat monthly subscription | Learning concepts, drafting, one-off questions | Weeks 0–8 (as a tutor) |
| **APIs** | Claude API, OpenAI API, Gemini API, ElevenLabs | Pay-per-token (or per character/credit) | Building repeatable software, evals, and apps | Weeks 4–8 |
| **AI coding CLIs & agentic IDEs** | **Claude Code**, **OpenAI Codex CLI**, **Snowflake Cortex Code CLI**, **Antigravity** | Subscription plan, free tier, or API billing | Navigating repos, editing files, running tests, querying schemas | Awareness in Week 0; hands-on in Week 7 |

### Why coding CLIs wait until Week 7

Coding agents are built on the **exact same tool-calling agent loop** you build yourself in Week 6 — except instead of only `get_schema` and `run_sql`, their tools read files, run terminal commands, inspect Git diffs, and (in data-native tools like Snowflake Cortex Code CLI) inspect live database catalogs under RBAC.

- In **Weeks 1–6**, type your own Python so you learn to read code, spot bugs, and explain every line in interviews.
- In **Week 7**, try a coding CLI or agentic IDE to review your app, catch edge cases, or draft tests — always checking every edit with `git diff` before keeping it.

---

## 2. Model tiers: Budget vs. Flagship (a 20×–40× gap)

Every major AI provider offers multiple **tiers** of models. Picking the right tier is often a bigger lever than switching providers. *(Rates below are approximate late-2026 standard API benchmarks — always check each provider's live pricing page before building a real budget.)*

| Tier | Examples | Typical API price (per 1M tokens) | Approx. in ₹ (at ₹93 per USD) | Best used for |
| --- | --- | --- | --- | --- |
| **Budget / Fast** | **GPT-6 Luna**, **Claude Haiku**, **Gemini Flash** | ~$0.10 input / $0.50 output | ~₹9 in / ₹46 out | High-volume, routine, well-defined tasks (classification, summaries, straightforward SQL) |
| **Workhorse / Flagship** | **GPT-6 Sol**, **Claude Sonnet**, **Gemini Pro** | ~$2.00 input / $10.00 output (**20×**) | ~₹186 in / ₹930 out | Complex reasoning, multi-step agents, harder SQL, nuanced writing |
| **Peak / Heavy** | **Claude Opus**, **GPT-6 Astra** | ~$4.00+ input / $20.00+ output (**40×**) | ~₹372+ in / ₹1,860+ out | Hardest architecture, deep analysis, or edge cases where accuracy pays for itself |

### Always price input and output separately

Output tokens typically cost **5× more** than input tokens:

```text
Cost = (tokens in × input price + tokens out × output price) × number of calls
```

---

## 3. Four practical levers to cut AI bills by 50–90%

1. **Test a budget tier first (model routing):** Run your 20-question eval on both a budget model (like GPT-6 Luna or Claude Haiku) and a flagship model (like GPT-6 Sol or Claude Sonnet). If the budget model scores 18/20 for ₹0.02/query and the flagship scores 19/20 for ₹0.40/query, route simple questions to the budget tier and escalate only hard cases.
2. **Prompt caching:** Reusing the same long system prompt or database schema across calls lets providers serve cached input tokens at **5%–10% of normal input cost** (a 90%–95% discount on that repeated prefix).
3. **Batch APIs:** For overnight jobs, bulk document tagging, or large offline eval suites that can wait up to 24 hours, Batch APIs typically cut input and output prices by **50%**.
4. **Watch coding CLI billing (subscription vs. raw API):** An agentic coding CLI resends your conversation and file context on every tool call (often 20–50 calls in one session). Running it on a raw pay-per-token API key can burn $5 in a single afternoon — use a flat-rate subscription, free tier, or strict spending limit instead.

---

## 4. Open-weight and local models (Ollama, Llama, Qwen, DeepSeek, Sarvam)

Not every model is accessed only through a US cloud API:

- **Open-weight models** (such as Llama, Qwen, DeepSeek, Gemma, or India-focused models like Sarvam) publish their weight files so you or a company can run them on your own servers or a private cloud.
- **Running locally with [Ollama](https://ollama.com/):** On an Apple Silicon Mac (16 GB+ RAM recommended), Ollama lets you download and run smaller open-weight models locally with zero per-token cost and no data leaving your machine.
- **When companies choose open-weight/self-hosted vs. hosted APIs:**
  - Choose **hosted APIs** to start fast, pay only for what you use, and get top accuracy without managing GPUs.
  - Choose **open-weight / self-hosted** when strict data-residency rules forbid external APIs, when massive predictable volume makes renting GPUs cheaper than per-token pricing, or when you need strong regional language support (for example, Indian languages with Sarvam).

---

## 5. Data privacy rules of thumb

- **Free consumer chat apps** may use your chats to improve future models unless you opt out in settings. **Never paste real company databases, customer PII, or confidential contracts into a free chat.**
- **Paid developer APIs** (Claude API, OpenAI API, paid Gemini API) generally do **not** train on your API inputs by default — whereas free API tiers (such as the free Gemini AI Studio tier) may.
- For real company projects in India, check compliance with the **DPDP Act** (Digital Personal Data Protection Act) and your employer's data-handling policy before sending personal data to any external endpoint.

---

## 6. Decoding API & HTTP errors (Weeks 4–8)

When an API call fails, look at the **HTTP status code** in the error message:

| Status code | Meaning | What to check |
| --- | --- | --- |
| `400 Bad Request` | Your request was malformed | Wrong parameter name, typo in `model="..."`, or prompt too large |
| `401 Unauthorized` | Authentication failed | Missing `.env`, forgot `load_dotenv()`, typo in key name, or revoked key |
| `403 Forbidden` | Key is valid, but access is denied | Model not enabled on your account, or billing/region restriction |
| `429 Too Many Requests` | Rate limit or quota exceeded | Sending calls too fast (add a brief pause) **or** prepaid API credit hit $0 |
| `500` / `502` / `503` | Temporary provider outage | Not your bug — wait a few seconds and retry with `try`/`except` |
| `Timeout` | Network or model took too long | Check Wi-Fi, increase timeout slightly, or catch cleanly in `try`/`except` |

Back to: [Guides index](README.md) · [Course home](../README.md)
