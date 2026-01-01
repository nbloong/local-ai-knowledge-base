from pathlib import Path
from loaders.pdf_loader import parse_pdf

RAW_DIR = Path("data/raw/pdf")
PARSED_DIR = Path("data/parsed/pdf")

print("🔍 Scanning PDF directory...")

for pdf in RAW_DIR.glob("*.pdf"):
    out = PARSED_DIR / f"{pdf.stem}.txt"
    parse_pdf(pdf, out)
    print(f"✅ Parsed: {pdf.name}")

print("🎉 All PDFs processed.")
