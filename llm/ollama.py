import requests
import json
from llm.base import LLM

class OllamaLLM(LLM):
    def __init__(self, model="qwen2.5:3b"):
        self.url = "http://localhost:11434/api/generate"
        self.model = model

    def generate(self, prompt: str) -> str:
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": True
        }

        r = requests.post(
            self.url,
            json=payload,
            stream=True,
            timeout=300
        )

        out = []
        for line in r.iter_lines(decode_unicode=True):
            if not line:
                continue
            data = json.loads(line)
            if "response" in data:
                out.append(data["response"])
            if data.get("done"):
                break

        return "".join(out).strip()
