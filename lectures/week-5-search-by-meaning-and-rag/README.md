# Lecture 5: Search by meaning and RAG

Search by meaning with embeddings, store vectors in Postgres with pgvector, and build a tested document Q&A tool that cites its sources.

## Learning goals

By Saturday, you can:

1. Turn text into embeddings and measure how alike two pieces of text are.
2. Explain RAG and why it cuts down made-up answers.
3. Store and search vectors in Postgres with pgvector.
4. Build and test a document Q&A tool that cites its sources.

## Lecture

Slides: [Week5_Search_by_meaning_and_RAG.pdf](Week5_Search_by_meaning_and_RAG.pdf). Go through them at the start of the week. The main ideas and key notes:

- **Keyword search and search by meaning:** Most real systems use both together (hybrid search).
- **RAG: retrieval-augmented generation:** RAG is the most common way companies use their own documents with AI.
- **Chunking and citations:** Most RAG failures are retrieval failures — bad chunking or missing context — not model failures. Always inspect the retrieved chunks first.
- **pgvector: search by meaning in Postgres:** This is where a database background is a major advantage over most people starting out.

## Readings and videos

- An IBM Technology explainer on RAG, on the [IBM Technology](https://www.youtube.com/@IBMTechnology) channel.
- [pgvector](https://github.com/pgvector/pgvector) and Supabase's [vector columns guide](https://supabase.com/docs/guides/ai/vector-columns).
- Reference guide: [Supabase and Postgres Tips](../../guides/supabase-and-postgres.md).

Problem set: [Problem set 5](../../psets/pset5.md) · [Guides](../../guides/README.md) · [Schedule](../../schedule.md) · [Syllabus](../../syllabus.md)
