import chromadb
from sentence_transformers import SentenceTransformer
from clean_pdf import read_pages
from chunk_pdf import make_chunks

model = SentenceTransformer("all-MiniLM-L6-v2")
client = chromadb.PersistentClient(path="chroma_db")
collection = client.get_or_create_collection(
    "notes", metadata={"hnsw:space": "cosine"})

chunks = make_chunks(read_pages("notes.pdf"))
texts = [c["text"] for c in chunks]
collection.upsert(
    ids=[str(i) for i in range(len(chunks))],
    documents=texts,
    embeddings=model.encode(texts).tolist(),
    metadatas=[{"page": c["page"]} for c in chunks])

def search(question, k=3):
    result = collection.query(
        query_embeddings=model.encode([question]).tolist(), n_results=k)
    return list(zip(result["documents"][0], result["metadatas"][0]))

if __name__ == "__main__":
    while True:
        question = input("\nAsk (or press Enter to quit): ")
        if not question:
            break
        for text, meta in search(question):
            print("Page", meta["page"], "-", text[:100])