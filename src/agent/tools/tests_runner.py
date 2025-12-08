import subprocess

def run_tests(root: str) -> dict:
    proc = subprocess.run(["pytest", "-q"], cwd=root, capture_output=True, text=True)
    return {"ok": proc.returncode == 0, "stdout": proc.stdout, "stderr": proc.stderr}
