from sentence_transformers import SentenceTransformer, util
from clean_pdf import read_pages
from chunk_pdf import make_chunks

chunks = make_chunks(read_pages("notes.pdf"))
model = SentenceTransformer("all-MiniLM-L6-v2")

vectors = model.encode([c["text"] for c in chunks])
print("Shape:", vectors.shape)

question = "What does a LEFT JOIN return?"
scores = util.cos_sim(model.encode(question), vectors)[0]
best = int(scores.argmax())

print("Best page:", chunks[best]["page"])
print(chunks[best]["text"])