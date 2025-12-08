from pathlib import Path

def load_system_prompt() -> str:
    path = Path(__file__).parent / "instructions" / "system_prompt.txt"
    return path.read_text(encoding="utf-8")
