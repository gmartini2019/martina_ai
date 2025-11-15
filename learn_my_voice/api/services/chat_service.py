import json
from datetime import datetime
from pathlib import Path
from .ollama_client import OllamaClient

DATA_PATH = Path("data/conversations.jsonl")

class ChatService:
    def __init__(self, model="qwen2:7b"):
        self.client = OllamaClient(model_name=model)
        DATA_PATH.parent.mkdir(parents=True, exist_ok=True)

    def chat(self, user_message: str) -> str:
        history = self.get_history()[-10:]  
        messages = []

        for turn in history:
            messages.append({"role": "user", "content": turn["user"]})
            messages.append({"role": "assistant", "content": turn["model"]})

        messages.append({"role": "user", "content": user_message})

        reply = self.client.chat(messages)

        self._log_conversation(user_message, reply)
        return reply


    def _log_conversation(self, user_message: str, model_reply: str):
        record = {
            "timestamp": datetime.utcnow().isoformat(),
            "user": user_message,
            "model": model_reply
        }
        with open(DATA_PATH, "a") as f:
            f.write(json.dumps(record) + "\n")

    def get_history(self) -> list[dict]:
        if not DATA_PATH.exists():
            return []
        with open(DATA_PATH) as f:
            return [json.loads(line) for line in f]
