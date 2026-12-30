import os
from flask import Flask, render_template, request
from answer import ask
from ingest import ingest
from readers import READERS
from quiz import make_quiz

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024   # 10 MB limit
os.makedirs("uploads", exist_ok=True)


@app.route("/", methods=["GET", "POST"])
def home():
    question = answer = message = ""

    if request.method == "POST":
        file = request.files.get("pdf")
        ext = os.path.splitext(file.filename)[1].lower() if file else ""
        if ext in READERS:
            path = os.path.join("uploads", "current" + ext)
            file.save(path)
            try:
                count = ingest(path)
                message = "Notes uploaded." if count else "No text found in this file."
            except Exception as e:
                print(e)
                message = "Could not process this file."
        elif file:
            message = "Please choose a PDF, DOCX, PPTX or TXT file."
        else:
            question = request.form.get("question", "").strip()
            if question:
                answer = ask(question)

    return render_template("index.html", question=question,
                           answer=answer, message=message)


@app.route("/quiz")
def quiz():
    try:
        questions = make_quiz()
    except Exception as e:
        print(e)
        questions = []
    return render_template("quiz.html", questions=questions)


if __name__ == "__main__":
    app.run(debug=True)
