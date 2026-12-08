# Problem set 5: Search by meaning and RAG

Do this after [Lecture 5](../lectures/week-5-search-by-meaning-and-rag/README.md). Monday to Friday about 1.5 hours a day, Saturday about 4 hours.

## Day by day

### Monday: Embeddings in practice (1.5 hours)

- In the project folder, `pip install sentence-transformers`. It downloads a few hundred MB, so start it early.
- Embed the 10 sentences from week 2 and compute how similar each pair is. Compare with his own guesses.
- On an Intel Mac this install may fail. If it does, use the embeddings in the Gemini API instead.

### Tuesday: RAG and pgvector (1.5 hours)

- Watch the IBM RAG explainer.
- Open a free Supabase project, which is hosted Postgres with pgvector. Nothing to install on the Mac.
- Store the 10 sentence embeddings in a table with a vector column and find the closest pairs with a query.

### Wednesday: MCP, part 1 (1.5 hours)

- Read the MCP introduction.
- Start the DeepLearning.AI MCP course.

### Thursday: MCP, part 2 (1.5 hours)

- Finish the MCP course.
- Journal: name one company system he knows that would be worth an MCP connector, and why.

### Friday: Document Q&A, part 1 (1.5 hours)

- Pick 10 public PDFs, such as a state government's public FAQs or a product's manuals.
- Read their text with `pip install pypdf` and split it into chunks of a few paragraphs.

### Saturday: Document Q&A, part 2 (4 hours)

- Embed the chunks, store them in a Supabase table, and answer questions with citations.
- Optional, if time is left: compare keyword search (full-text), vector search, and both combined on the same 10 questions.
- DBA angle for the journal: index type and speed, filtering by document owner, and row-level security so users only retrieve what they may see.

## Due Saturday

- The document Q&A tool on GitHub, answering 10 test questions with sources.

## Explain-it checks this week

From the [Explain-it checklist](../explain-it-checklist.md): RAG, Vector search, MCP.

Sunday: day off.
