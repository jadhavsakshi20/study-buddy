from clean_pdf import read_pages

def make_chunks(pages, size=120, overlap=30):
    chunks = []
    for p in pages:
        words = p["text"].split()
        for start in range(0, len(words), size - overlap):
            piece = " ".join(words[start:start + size])
            chunks.append({"page": p["page"], "text": piece})
            if start + size >= len(words):
                break
    return chunks

if __name__ == "__main__":
    chunks = make_chunks(read_pages("notes.pdf"))
    print("Total chunks:", len(chunks))
    for c in chunks[:3]:
        print("\nPage", c["page"])
        print(c["text"])