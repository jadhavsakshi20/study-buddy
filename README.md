# Study Buddy

An AI study assistant that answers questions from your PDF notes and shows the page number.

## Problem
Searching long notes for one answer takes time, and general chatbots may answer from outside your syllabus.

## Features
- Answers questions from your own notes
- Shows the page number
- Says so when the answer isn't in the notes

## How It Works
PDF → Text cleaning → Chunking → Embeddings → Chroma search (top 3) → Groq LLM → Answer

## Tech Stack
- Python
- Chroma (all-MiniLM-L6-v2 embeddings)
- Groq API (openai/gpt-oss-120b)

## Project Structure
- `read_pdf.py`: reads the PDF
- `clean_pdf.py`: cleans the text
- `chunk_pdf.py`: splits it into chunks
- `embed_chunks.py`: creates embeddings
- `store_chunks.py`: stores chunks in Chroma
- `answer.py`: answers questions

## Setup
1. `pip install -r requirements.txt`
2. Create `.env` with `GROQ_API_KEY=your_key`
3. Add your PDF as `notes.pdf`
4. `python store_chunks.py`
5. `python answer.py`

## Testing
- Correct page ranked first for 8 of 10 questions, and in the top 3 for all 10
- Declined both out-of-scope questions tested

## Limitations
- Command line only
- PDF files only
- Scanned or handwritten pages are not supported

## Future Scope
- Web interface with PDF upload
- Word, PowerPoint and text files
- Quiz and flashcard generation

## Author
Sakshi Jadhav