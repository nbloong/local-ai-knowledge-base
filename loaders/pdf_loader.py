from pypdf import PdfReader
from pathlib import Path

def parse_pdf(src: Path, dst: Path):
    reader = PdfReader(src)
    text = []

    for i, page in enumerate(reader.pages):
        page_text = page.extract_text() or ""
        text.append(f"[SOURCE: {src.name} | Page {i+1}]\n{page_text}")

    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text("\n\n".join(text), encoding="utf-8")
