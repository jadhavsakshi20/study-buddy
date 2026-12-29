import os
import chromadb
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
llm = Groq(api_key=os.getenv("GROQ_API_KEY"))

db = chromadb.PersistentClient(path="chroma_db")   # match your folder
collection = db.get_or_create_collection("notes")            # match your collection name

def ask(question):
    results = collection.query(query_texts=[question], n_results=3)
    chunks = results["documents"][0]
    metas = results["metadatas"][0]

    context = "\n\n".join(
        f"[Page {m['page']}]\n{c}" for c, m in zip(chunks, metas)
    )

    system = (
        "You are a study assistant. Answer only from the notes given. "
        "Mention the page number you used. If the answer is not in the notes, "
        "say 'I could not find this in your notes.'"
    )

    response = llm.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": f"Notes:\n{context}\n\nQuestion: {question}"},
        ],
        temperature=0.2,
    )
    return response.choices[0].message.content

while True:
    q = input("\nAsk (or type exit): ")
    if q.lower() == "exit":
        break
    print(ask(q))