from pathlib import Path

PROMPT_DIR = Path("app/prompts")

def load_prompt(file_name : str) -> str:
    file_path = PROMPT_DIR / file_name

    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()