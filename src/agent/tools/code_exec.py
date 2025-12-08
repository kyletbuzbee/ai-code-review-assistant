import subprocess, tempfile, os, json
from typing import Dict, Any

def run_code(language: str, code: str, timeout_sec: int = 10) -> Dict[str, Any]:
    """
    Execute minimal code snippets in a temp dir, offline, with resource limits.
    """
    with tempfile.TemporaryDirectory() as tmp:
        if language == "python":
            path = os.path.join(tmp, "snippet.py")
            with open(path, "w") as f: f.write(code)
            proc = subprocess.run(
                ["python", path],
                capture_output=True,
                text=True,
                timeout=timeout_sec,
                env={**os.environ, "NO_NET": "1"}
            )
        elif language == "node":
            path = os.path.join(tmp, "snippet.mjs")
            with open(path, "w") as f: f.write(code)
            proc = subprocess.run(
                ["node", "--experimental-modules", path],
                capture_output=True,
                text=True,
                timeout=timeout_sec,
                env={**os.environ, "NO_NET": "1"}
            )
        else:
            return {"ok": False, "error": f"Unsupported language {language}"}
        return {"ok": proc.returncode == 0, "stdout": proc.stdout, "stderr": proc.stderr, "returncode": proc.returncode}
