# Embeddings with numpy

An embedding is a list of numbers that stands for a piece of text, placed so
that texts with a similar meaning get similar numbers. Search by meaning, the
core of RAG, is finding the closest lists. You first do the arithmetic by
hand and then let numpy do it for thousands of rows at once.

Goals:
- measure how alike two vectors are with cosine similarity
- chunk documents and return the closest chunks to a question
- do the same work on a whole matrix with numpy

Read in order: `01_vectors_and_cosine.py`, `02_numpy.py`,
`03_search_over_chunks.py`.

Feeds: FDE roadmap goals 10 (RAG with checked citations) and 12 (agent
orchestration, for its memory).

Lessons 1 and 3 need no installs. Lesson 2 uses numpy:

    python3 -m pip install numpy

Without it the lesson runs and says which checks were skipped. The vectors here
are built by counting words, which needs no model. Real embeddings come from a
trained model and are used the same way.
