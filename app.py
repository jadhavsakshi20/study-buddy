import os
from flask import Flask, render_template, request
from answer import ask
from ingest import ingest

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024   # 10 MB limit
os.makedirs("uploads", exist_ok=True)


@app.route("/", methods=["GET", "POST"])
def home():
    question = answer = message = ""

    if request.method == "POST":
        file = request.files.get("pdf")
        if file and file.filename.lower().endswith(".pdf"):
            path = os.path.join("uploads", "current.pdf")
            file.save(path)
            try:
                count = ingest(path)
                message = "Notes uploaded." if count else "No text found in this PDF."
            except Exception as e:
                print(e)
                message = "Could not process this PDF."
        elif file:
            message = "Please choose a PDF file."
        else:
            question = request.form.get("question", "").strip()
            if question:
                answer = ask(question)

    return render_template("index.html", question=question,
                           answer=answer, message=message)


if __name__ == "__main__":
    app.run(debug=True)