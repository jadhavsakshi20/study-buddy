from answer import collection
from clean_pdf import read_pages
from chunk_pdf import make_chunks


def ingest(path):
    chunks = make_chunks(read_pages(path))
    if not chunks:
        return 0

    old_ids = collection.get()["ids"]
    if old_ids:
        collection.delete(ids=old_ids)   # remove the previous notes

    collection.add(
        ids=[str(i) for i in range(len(chunks))],
        documents=[c["text"] for c in chunks],
        metadatas=[{"page": c["page"]} for c in chunks],
    )
    return len(chunks)