# A simple RAG system

RAG stands for retrieval augmented generation: your program looks up the
passages that are about a question and gives them to the model along with it.
This is how a model can answer from documents it has never seen. Chapter 45
built the search, and this chapter adds storage and the answer.

Goals:
- cut documents into chunks and turn each one into a vector on your computer
- store the vectors in SQLite and get back the closest ones
- build a prompt with sources, and say "I do not know" when nothing fits

Read in order: `01_chunk_and_embed.py`, `02_store_and_retrieve.py`,
`03_answer_with_sources.py`. The system itself is `rag.py`, short enough to read in one go,
and the documents are in `handbook/`. Ask it something:

    python3 rag.py "how long does a refund take"

Feeds: FDE roadmap goal 10 (RAG with checked citations).

No installs and no API key needed. The default embedding matches words, and
`offline_model.py` stands in for the model. Two optional upgrades, one at a
time or both:

A real embedding model that matches meanings. It runs on your computer with no
key, after one download of about 130 MB:

    python3 -m pip install fastembed
    export PYLEARN_REAL_EMBEDDINGS=1
    python3 rag.py "I want my money back"

Lesson 1 then compares a few sentences with it, and `rag.py` searches with it.

A real model to write the answer, billed to your key:

    python3 -m pip install anthropic
    export ANTHROPIC_API_KEY=...        # your own key, never written in a file
    export PYLEARN_LIVE=1
    python3 rag.py "how long does a refund take"

With those set, `rag.py` sends the passages it found to Claude and prints the
answer, and so does the last section of `03_answer_with_sources.py`. Without
`PYLEARN_LIVE` and the key, both stay offline.
