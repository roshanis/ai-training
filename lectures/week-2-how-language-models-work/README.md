# Lecture 2: How language models work

Tokens, next-token prediction, embeddings, attention, how assistants are made, and why they make things up. The week ends with your first talk.

## Learning goals

By Saturday, you can:

1. Explain tokens and why they drive cost and limits.
2. Explain how a model writes a whole answer one token at a time.
3. Explain embeddings and attention in plain words.
4. Explain how a text-predictor becomes an assistant, and why it sometimes makes things up.
5. Give a 10-minute talk on how a chat assistant answers a question, with no slides.

## Lecture

Slides: [Week2_How_language_models_work.pdf](Week2_How_language_models_work.pdf). Go through them at the start of the week. The main ideas and key notes:

- **Tokens:** Tokens are the unit of cost and of memory. Hindi and other Indian languages often take more tokens for the same meaning, so they cost more.
- **Next-token prediction:** That is all an LLM does. Everything else — being helpful, following instructions — comes from how it was trained.
- **Embeddings and attention:** A transformer is a stack of attention layers plus small networks. All five assistants are transformers.
- **From text-predictor to assistant:** The base model only continues text. Fine-tuning on conversations teaches it to answer. Feedback teaches it which answers people prefer.
- **Context window and temperature:** This explains why a chatbot forgets the start of a long chat, and why the same question gets different answers.
- **Why models make things up:** Giving the model the facts is the idea behind RAG in week 5.

## Readings and videos

- [Tiktokenizer](https://tiktokenizer.vercel.app/), to see text cut into tokens.
- 3Blue1Brown, [Transformers, the tech behind LLMs](https://www.3blue1brown.com/lessons/gpt), and [Attention in transformers](https://www.3blue1brown.com/lessons/attention) if time allows.
- Karpathy, [Deep Dive into LLMs like ChatGPT](https://www.youtube.com/watch?v=7xTGNNLPyMI). It runs over 3 hours: the first hour this week, the rest by week 4.
- Python for Everybody, chapters 4 and 5.

Problem set: [Problem set 2](../../psets/pset2.md) · [Guides](../../guides/README.md) · [Schedule](../../schedule.md) · [Syllabus](../../syllabus.md)
