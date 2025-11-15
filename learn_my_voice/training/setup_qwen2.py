from transformers import AutoModelForCausalLM, AutoTokenizer
from pathlib import Path

def download_qwen_model(model_name="Qwen/Qwen2-7B", target_dir="models/qwen2-7b"):
    Path(target_dir).mkdir(parents=True, exist_ok=True)
    print(f"📦 Downloading {model_name} to {target_dir}...")

    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForCausalLM.from_pretrained(model_name)

    tokenizer.save_pretrained(target_dir)
    model.save_pretrained(target_dir)

    print("✅ Download complete!")

if __name__ == "__main__":
    download_qwen_model()
