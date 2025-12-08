def score_example(inp: str, out: str) -> float:

    # Placeholder: implement custom scoring logic per rubric.md

    # E.g., check structure, keyword presence, etc.

    score = 0.0

    if "Plan:" in out and "Acceptance:" in out:

        score += 0.4

    if "<" in out and ">" in out:  # code-like

        score += 0.3

    if "tests" in out.lower():

        score += 0.2

    if "security" in inp.lower() and "non-root" in out.lower():

        score += 0.1

    return min(score, 1.0)

# Higher order functions for batch grading, etc.
