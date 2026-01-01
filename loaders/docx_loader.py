from docx import Document
from pathlib import Path

def parse_docx(src: Path, dst: Path):
    doc = Document(src)
    text = "\n".join(p.text for p in doc.paragraphs)

    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(
        f"[SOURCE: {src.name}]\n{text}",
        encoding="utf-8"
    )
