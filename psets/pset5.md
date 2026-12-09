# Problem set 5: Search by meaning and RAG

Do this after [Lecture 5](../lectures/week-5-search-by-meaning-and-rag/README.md). Monday to Friday about 1.5 hours a day, Saturday about 4 hours.

## Day by day

### Monday: Embeddings in practice (1.5 hours)

- In your active `.venv`, run `pip install sentence-transformers`. It downloads PyTorch and a local embedding model (roughly 600 MB to 1.5 GB), so start it early.
- Embed the 10 sentences from week 2 and compute how similar each pair is. Compare with your own guesses.
- On an Intel Mac or a slow connection, that install may fail or stall. If it does, use OpenAI's `text-embedding-3-small` model (using your existing week 4 OpenAI key; it costs fractions of a rupee) or Gemini embeddings instead.

### Tuesday: RAG and pgvector (1.5 hours)

- Watch the IBM Technology RAG explainer.
- Open a free Supabase project, which is hosted Postgres with pgvector — nothing to install on your Mac. Install the Python Postgres driver with `pip install "psycopg[binary]"` (keep the quotes for macOS `zsh`) and copy the **Session pooler** connection string into `.env` (see [Supabase and Postgres Tips](../guides/supabase-and-postgres.md)).
- Store the 10 sentence embeddings in a table with a `vector` column and find the closest pairs with a SQL query.

### Wednesday: Document Q&A, part 1 (1.5 hours)

- Pick 10 public PDFs, such as a state government's public FAQs or a product's manuals.
- Install `pip install pypdf`, extract text page by page, and split it into overlapping chunks of a few paragraphs while keeping each chunk's filename and page number.

### Thursday: Document Q&A, part 2 (1.5 hours)

- Embed the chunks and store them (with filename and page number) in a Supabase table.
- Write the Q&A function: embed the user's question, retrieve the top matching chunks from Postgres, and prompt the model to answer only from those chunks with citations.

### Friday: Test and improve (1.5 hours)

- Write 10 test questions with known answers from your PDFs, plus 2 questions the PDFs cannot answer (where the right reply is that the documents do not say).
- For every wrong answer, inspect the retrieved chunks first to see whether retrieval or prompting failed, then tune chunk size or `LIMIT k`.

### Saturday: Hybrid search and DBA review (4 hours)

- Compare keyword search (Postgres full-text search with `tsvector`), vector search, and both combined on your 10 test questions.
- Record your before/after scores in `README.md`, check `git status` so `.env` and `.venv/` stay ignored, and push to GitHub.
- DBA angle for your journal: HNSW vs. IVFFlat index speed and accuracy, filtering by document owner (`WHERE`), and row-level security so users only retrieve what they may see.

## Due Saturday

- The document Q&A tool on GitHub, answering 10 test questions with sources (plus 2 unanswerable questions refused) and a README with your scores.

## Explain-it checks this week

From the [Explain-it checklist](../explain-it-checklist.md): RAG, Vector search.

Sunday: day off.
