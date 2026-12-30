import os
from answer import collection
from chunk_pdf import make_chunks
from readers import READERS


def ingest(path):
    reader, unit = READERS[os.path.splitext(path)[1].lower()]
    chunks = make_chunks(reader(path))
    if not chunks:
        return 0

    old_ids = collection.get()["ids"]
    if old_ids:
        collection.delete(ids=old_ids)

    collection.add(
        ids=[str(i) for i in range(len(chunks))],
        documents=[c["text"] for c in chunks],
        metadatas=[{"page": c["page"], "unit": unit} for c in chunks],
    )
    return len(chunks)