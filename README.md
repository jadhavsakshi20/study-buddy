# Study Buddy

An AI study assistant that answers questions from your PDF notes and shows the page number.

## Problem
Searching long notes for one answer takes time, and general chatbots may answer from outside your syllabus.

## Features
- Upload a PDF from the web page
- Ask questions from your own notes
- Shows the page number
- Says so when the answer isn't in the notes

## How It Works
PDF → Text cleaning → Chunking → Embeddings → Chroma search (top 6) → Groq LLM → Answer

## Tech Stack
- Python, Flask
- HTML, Bootstrap
- Chroma (all-MiniLM-L6-v2 embeddings)
- Groq API (openai/gpt-oss-120b)

## Project Structure
- `app.py`: web app
- `ingest.py`: processes an uploaded PDF
- `answer.py`: searches the notes and answers
- `read_pdf.py`, `clean_pdf.py`, `chunk_pdf.py`: read, clean and split text
- `embed_chunks.py`, `store_chunks.py`: command-line embedding and storage
- `templates/index.html`: web page

## Setup
1. `pip install -r requirements.txt`
2. Create `.env` with `GROQ_API_KEY=your_key`
3. `python app.py`
4. Open http://127.0.0.1:5000 and upload a PDF

## Testing
- Early retrieval test (top 3): correct page ranked first for 8 of 10 questions, and in the top 3 for all 10

## Limitations
- PDF files only
- Scanned or handwritten pages are not read
- One set of notes at a time

## Future Scope
- Word, PowerPoint and text files
- Quiz and flashcard generation

## Author
Sakshi Jadhav