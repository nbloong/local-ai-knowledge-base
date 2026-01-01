import pickle
from pathlib import Path
import faiss
from sentence_transformers import SentenceTransformer

DATA_DIR = Path("data")
VECTOR_DIR = Path("vector_store")
MODEL_NAME = "paraphrase-multilingual-MiniLM-L12-v2"
CHUNK_SIZE = 500

model = SentenceTransformer(MODEL_NAME)

def chunk_text(text):
    return [text[i:i+CHUNK_SIZE] for i in range(0, len(text), CHUNK_SIZE)]

documents = []

# parsed 文件
for p in (DATA_DIR / "parsed").rglob("*.txt"):
    documents.append(p.read_text(encoding="utf-8"))

# notes
for p in (DATA_DIR / "notes").rglob("*.md"):
    documents.append(p.read_text(encoding="utf-8"))

# user memory
memory = DATA_DIR / "user_memory.md"
if memory.exists():
    documents.append(memory.read_text(encoding="utf-8"))

chunks = []
for doc in documents:
    chunks.extend(chunk_text(doc))

embeddings = model.encode(chunks).astype("float32")

index = faiss.IndexFlatL2(embeddings.shape[1])
index.add(embeddings)

VECTOR_DIR.mkdir(exist_ok=True)
faiss.write_index(index, str(VECTOR_DIR / "index.faiss"))

with open(VECTOR_DIR / "chunks.pkl", "wb") as f:
    pickle.dump(chunks, f)

print(f"✅ Ingest complete: {len(chunks)} chunks")
