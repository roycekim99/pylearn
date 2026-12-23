# Solutions

## 01_chunk_and_embed.py
```python
def ex_paragraphs(text):
    blocks = ("\n".join(line for line in block.splitlines()
                        if not line.startswith("#")).strip()
              for block in text.split("\n\n"))
    return [b for b in blocks if b]


def ex_pack(sentences, limit):
    chunks = []
    for sentence in sentences:
        if chunks and len(chunks[-1]) + 1 + len(sentence) <= limit:
            chunks[-1] += " " + sentence
        else:
            chunks.append(sentence)
    return chunks


def ex_count_vector(text, vocabulary):
    found = words(text)
    vector = [found.count(term) for term in vocabulary]
    length = sum(x * x for x in vector) ** 0.5
    return [x / length for x in vector] if length else vector
```

## 02_store_and_retrieve.py
```python
def ex_save(db, rows):
    db.execute("CREATE TABLE notes (source TEXT, body TEXT, vector TEXT)")
    db.executemany("INSERT INTO notes VALUES (?, ?, ?)",
                   [(source, body, json.dumps(vector)) for source, body, vector in rows])


def ex_load(db, source):
    found = db.execute("SELECT body, vector FROM notes WHERE source = ?", (source,))
    return [(body, json.loads(vector)) for body, vector in found]


def ex_best(query, rows, k, floor):
    scored = [(sum(a * b for a, b in zip(query, vector)), body) for body, vector in rows]
    return [body for score, body in sorted(scored, reverse=True) if score >= floor][:k]
```

## 03_answer_with_sources.py
```python
def ex_cited(reply, found):
    numbers = map(int, re.findall(r"\[(\d+)\]", reply))
    return list(dict.fromkeys(found[n - 1][1] for n in numbers if 1 <= n <= len(found)))


def ex_grounded(reply, count):
    numbers = [int(n) for n in re.findall(r"\[(\d+)\]", reply)]
    return bool(numbers) and all(1 <= n <= count for n in numbers)


def ex_rag(store, question, client):
    found = retrieve(store, question)
    if not found:
        return "I do not know.", []
    reply = client.messages.create(
        model="claude-sonnet-5-6", max_tokens=300,
        messages=[{"role": "user", "content": build_prompt(question, found)}])
    text = "".join(block.text for block in reply.content if block.type == "text")
    return text, ex_cited(text, found)
```
