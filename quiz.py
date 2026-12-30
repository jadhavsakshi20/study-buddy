import json
import os
import random
from answer import collection, get_llm


def make_quiz(n=5):
    if not os.getenv("GROQ_API_KEY"):
        return []

    data = collection.get()
    notes = list(zip(data["documents"], data["metadatas"]))
    if not notes:
        return []

    picked = random.sample(notes, min(6, len(notes)))
    context = "\n\n".join(
        f"[{m.get('unit', 'Page')} {m['page']}]\n{d}" for d, m in picked
    )

    system = (
        f"Make {n} multiple-choice questions about the notes given. "
        "Each has 4 options and exactly one correct answer. Reply in JSON with "
        'a key "questions", a list where each item has: '
        '"question"; "options" (4 strings); "answer" (position 0 to 3); '
        '"option_info" (4 strings, one per option, saying in easy words what '
        "it means or is used for); "
        '"simple" (explain the correct answer to a beginner in very easy words '
        "with one everyday real-life scenario, no jargon, at most 4 sentences; "
        "the scenario must match how the concept really works); "
        '"explanation" (the accurate technical explanation, at most 3 sentences); '
        '"example" (a short technical example using every key term in the '
        "question; for SQL give a complete query with a comment on each clause); "
        '"chart" (only if the question is about a chart type: '
        '{"type": "line", "bar" or "pie", showing the correct chart, '
        '"labels": [...], "values": [numbers]}, otherwise null); '
        '"steps" (for a chart: how to draw it; for a process: its stages, '
        "naming each term; otherwise an empty list); "
        '"source" (such as "Page 1"). '
        "Examples and sample numbers may be your own, but keep them correct."
    )

    response = get_llm().chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": context},
        ],
        response_format={"type": "json_object"},
        temperature=0.3,
    )
    questions = json.loads(response.choices[0].message.content)["questions"]
    return [q for q in questions
            if len(q.get("options", [])) == 4
            and len(q.get("option_info") or []) == 4
            and q.get("answer") in (0, 1, 2, 3)]
