# Study Buddy

An AI study assistant that answers questions from your notes and shows where the answer came from.

## Problem
Searching long notes for one answer takes time, and general chatbots may answer from outside your syllabus.

## Features
- Upload PDF, Word, PowerPoint or text files
- Ask questions from your own notes
- Shows the page, slide or part number
- Says so when the answer isn't in the notes

## How It Works
File → Text extraction → Chunking → Embeddings → Chroma search (top 6) → Groq LLM → Answer

## Tech Stack
- Python, Flask
- HTML, Bootstrap
- Chroma (all-MiniLM-L6-v2 embeddings)
- PyMuPDF, python-docx, python-pptx
- Groq API (openai/gpt-oss-120b)

## Project Structure
- `app.py`: web app
- `ingest.py`: processes an uploaded file
- `readers.py`: reads each file type
- `answer.py`: searches the notes and answers
- `read_pdf.py`, `clean_pdf.py`, `chunk_pdf.py`: read, clean and split text
- `embed_chunks.py`, `store_chunks.py`: command-line embedding and storage
- `templates/index.html`: web page

## Setup
1. `pip install -r requirements.txt`
2. Create `.env` with `GROQ_API_KEY=your_key`
3. `python app.py`
4. Open http://127.0.0.1:5000 and upload your notes

## Testing
- Early retrieval test on a PDF (top 3): correct page ranked first for 8 of 10 questions, and in the top 3 for all 10
- Uploads tried with PDF, Word, PowerPoint and text files

## Limitations
- Old .doc and .ppt files are not supported
- Scanned or handwritten pages are not read
- One set of notes at a time

## Future Scope
- Quiz and flashcard generation

## Author
Sakshi Jadhav