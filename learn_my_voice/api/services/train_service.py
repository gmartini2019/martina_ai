import subprocess
from datetime import datetime
from pathlib import Path

class TrainService:
    def __init__(self):
        self.status = "idle"

    def run_training(self):
        self.status = "running"
        try:
            print("🧠 Starting fine-tuning process...")
            subprocess.run(
                ["python", "training/finetune_lora.py"],
                check=True
            )
            self.status = f"completed ({datetime.utcnow().isoformat()})"
        except Exception as e:
            self.status = f"failed: {e}"

    def get_status(self):
        return {"status": self.status}
