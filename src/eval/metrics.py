def complexity_score(code: str) -> float:
    # Simple proxy: count branching keywords
    return sum(code.count(k) for k in ["if ", "for ", "while ", "try:"])

def acceptance(report: dict) -> dict:
    return {
        "lint_ok": report["lint"]["ok"],
        "tests_ok": report["tests"]["ok"],
        "complexity_delta": report["complexity_before"] - report["complexity_after"],
    }
