import requests
import json

class OllamaClient:
    def __init__(self, model_name="qwen2:7b", base_url="http://localhost:11434/api/chat"):
        self.model = model_name
        self.base_url = base_url

    def chat(self, messages: list[dict]) -> str:
        print(messages)
        payload = {
            "model": self.model,
            "messages": messages,
            "stream": False
        }

        try:
            response = requests.post(self.base_url, json=payload, timeout=60)
            response.raise_for_status()
            data = response.json()
            return data.get("message", {}).get("content", "").strip()
        except Exception as e:
            print(f"❌ Ollama request failed: {e}")
            return ""

