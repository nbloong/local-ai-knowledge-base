from pathlib import Path
from datetime import datetime

DATA_DIR = Path("data")
MEMORY_FILE = DATA_DIR / "user_memory.md"

def save_note(question, answer):
    DATA_DIR.mkdir(exist_ok=True)

    with open(MEMORY_FILE, "a", encoding="utf-8") as f:
        f.write("\n\n---\n")
        f.write(f"### Learned on {datetime.now().isoformat()}\n")
        f.write(f"Q: {question}\n")
        f.write(f"A: {answer}\n")
