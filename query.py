import sys
import os
import faiss
import pickle
from sentence_transformers import SentenceTransformer

from llm.ollama import OllamaLLM
# 未来切 GPT：
# from llm.gpt import GPTLLM

from memory import save_note

SYSTEM_IDENTITY = """
You are a local AI assistant created by Mr. Ng.
You assist with Singapore Workplace Safety and Health (WSH) knowledge.
"""

VECTOR_DIR = "vector_store"
MODEL_NAME = "paraphrase-multilingual-MiniLM-L12-v2"
TOP_K = 1

print("🟢 Local AI query system started")

model = SentenceTransformer(MODEL_NAME)
index = faiss.read_index(f"{VECTOR_DIR}/index.faiss")

with open(f"{VECTOR_DIR}/chunks.pkl", "rb") as f:
    chunks = pickle.load(f)

print(f"📚 Loaded {len(chunks)} chunks")

# 当前使用本地 Ollama
llm = OllamaLLM(model="qwen2.5:3b")

while True:
    query = input("\n❓ Ask a question (or type 'exit'): ").strip()
    if query.lower() in ("exit", "quit"):
        print("👋 Bye")
        break

    q_emb = model.encode([query]).astype("float32")
    _, indices = index.search(q_emb, TOP_K)
    context = chunks[indices[0][0]]

    prompt = f"""
{SYSTEM_IDENTITY}

You MUST base your answer strictly on the information provided in the context.
Do NOT use your general knowledge.
If the answer is not explicitly stated in the context, say:
"Based on the provided notes, this information is not available."

Answer casually but accurately.

Context:
{context}

Question:
{query}
"""

    answer = llm.generate(prompt)

    print("\n🧠 AI Answer:\n")
    print(answer)

    feedback = input("\n✍️ Correct / add info (or press Enter to skip): ").strip()
    if feedback:
        save_note(query, feedback)
        print("✅ Saved. Run ingest.py to update knowledge base.")
