import pymupdf

doc = pymupdf.open("notes.pdf")

for number, page in enumerate(doc, start=1):
    print(f"--- Page {number} ---")
    print(page.get_text())

doc.close()