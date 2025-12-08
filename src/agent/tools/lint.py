import subprocess

def run_lint(root: str) -> dict:
    proc = subprocess.run(["ruff", "check", root], capture_output=True, text=True)
    return {"ok": proc.returncode == 0, "stdout": proc.stdout, "stderr": proc.stderr}
