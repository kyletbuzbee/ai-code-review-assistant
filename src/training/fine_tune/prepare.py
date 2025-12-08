import json
from pathlib import Path

def validate_jsonl(path: str, input_key="input", output_key="output"):
    errors = []
    for i, line in enumerate(Path(path).read_text(encoding="utf-8").splitlines()):
        try:
            obj = json.loads(line)
            if input_key not in obj or output_key not in obj:
                errors.append(f"Line {i}: missing keys")
        except Exception as e:
            errors.append(f"Line {i}: {e}")
    return errors

if __name__ == "__main__":
    for p in [
        "src/training/datasets/base_instructions.jsonl",
        "src/training/datasets/evaluation_set.jsonl"
    ]:
        errs = validate_jsonl(p)
        print(p, "OK" if not errs else f"Errors: {errs}")
