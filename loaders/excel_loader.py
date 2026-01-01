import pandas as pd
from pathlib import Path

def parse_excel(src: Path, dst: Path):
    df = pd.read_excel(src)
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(
        f"[SOURCE: {src.name}]\n{df.to_string()}",
        encoding="utf-8"
    )
