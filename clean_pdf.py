import pymupdf

SKIP = ("Data Analytics Study Notes", "Course Handout")

def read_pages(path):
    pages = []
    doc = pymupdf.open(path)
    for number, page in enumerate(doc, start=1):
        lines = page.get_text().splitlines()
        kept = [line.strip() for line in lines
                if line.strip() and not line.strip().startswith(SKIP)]
        pages.append({"page": number, "text": " ".join(kept)})
    doc.close()
    return pages

if __name__ == "__main__":
    for p in read_pages("notes.pdf"):
        print(p["page"], len(p["text"].split()), "words")
        print(p["text"][:150], "\n")