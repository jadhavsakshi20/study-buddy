import os
import chromadb
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
load_dotenv(".env.development.local")
_llm = None


def get_llm():
    global _llm
    if _llm is None:
        _llm = Groq(api_key=os.getenv("GROQ_API_KEY"))
    return _llm

db = chromadb.PersistentClient(path="chroma_db")
collection = db.get_or_create_collection("notes")


def ask(question):
    if not os.getenv("GROQ_API_KEY"):
        return "GROQ_API_KEY is not set, so questions cannot be answered yet."

    results = collection.query(query_texts=[question], n_results=6)
    chunks = results["documents"][0]
    metas = results["metadatas"][0]
    print("Question:", question, "| Pages found:", [m["page"] for m in metas])

    context = "\n\n".join(
        f"[{m.get('unit', 'Page')} {m['page']}]\n{c}"
        for c, m in zip(chunks, metas)
    )

    system = (
        "You are a study assistant. Answer using only the notes given. "
        "The question may be a full sentence or just a keyword, and may use "
        "different spelling or wording from the notes. If the notes explain "
        "the topic, even partly, answer with what they say and give the page, "
        "slide or part number. Do not add outside knowledge. Write in plain "
        "text without Markdown symbols. Only if the notes say nothing about "
        "the topic, say 'I could not find this in your notes.'"
    )

    response = get_llm().chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": f"Notes:\n{context}\n\nQuestion: {question}"},
        ],
        temperature=0.2,
    )
    return response.choices[0].message.content


if __name__ == "__main__":
    while True:
        q = input("\nAsk (or type exit): ")
        if q.lower() == "exit":
            break
        print(ask(q))
