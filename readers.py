from docx import Document
from pptx import Presentation
from clean_pdf import read_pages


def split_parts(text, size=300):
    words = text.split()
    return [{"page": i // size + 1, "text": " ".join(words[i:i + size])}
            for i in range(0, len(words), size)]


def read_docx(path):
    doc = Document(path)
    lines = [p.text for p in doc.paragraphs]
    for table in doc.tables:
        for row in table.rows:
            lines.append(" | ".join(cell.text for cell in row.cells))
    return split_parts(" ".join(lines))


def shape_text(shapes):
    lines = []
    for shape in shapes:
        if hasattr(shape, "shapes"):          # grouped shapes
            lines += shape_text(shape.shapes)
        elif shape.has_text_frame:
            lines.append(shape.text_frame.text)
        elif getattr(shape, "has_table", False):
            for row in shape.table.rows:
                lines.append(" | ".join(cell.text for cell in row.cells))
    return lines


def read_pptx(path):
    slides = Presentation(path).slides
    return [{"page": n, "text": " ".join(shape_text(s.shapes))}
            for n, s in enumerate(slides, start=1)]


def read_txt(path):
    with open(path, encoding="utf-8-sig", errors="replace") as f:
        return split_parts(f.read())


# extension: (reader function, label used in answers)
READERS = {
    ".pdf": (read_pages, "Page"),
    ".docx": (read_docx, "Part"),
    ".pptx": (read_pptx, "Slide"),
    ".txt": (read_txt, "Part"),
}