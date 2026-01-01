from pathlib import Path
from PIL import Image
import pytesseract
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


def parse_image(src: Path, dst: Path):
    text = pytesseract.image_to_string(
        Image.open(src),
        lang="eng+chi_sim"
    )

    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(
        f"[SOURCE: {src.name}]\n{text}",
        encoding="utf-8"
    )
