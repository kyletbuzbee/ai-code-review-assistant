import json, random, os
from pathlib import Path

BRAND = os.getenv("ORG_NAME", "Properties 4 Creations")
REGION = os.getenv("REGION", "East Texas")

prompts = [
    "Refactor Python function to reduce cyclomatic complexity; add pytest.",
    "Build accessible React component with WCAG AA and Tailwind.",
    "Harden Dockerfile (non-root, pinned base), add CI lint+tests.",
    "Fix TypeScript bug with strict null checks; add Jest.",
]

def synth_output(prompt: str) -> str:
    # Template synthetic "gold" output
    return f"""Plan:
- Analyze code; propose minimal changes.
- Provide unified diffs and tests.
- Run: ruff check ., pytest -q

Regional tone: {BRAND} in {REGION} values clarity, accessibility, and trust.

Patch:
<INSERT_DIFFS>

Acceptance:
- Lint clean
- Tests green
- Accessibility checks where applicable
"""

def main():
    out = Path("src/training/datasets/base_instructions.jsonl")
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8") as f:
        for p in prompts:
            f.write(json.dumps({"input": p, "output": synth_output(p)}) + "\n")

if __name__ == "__main__":
    main()
