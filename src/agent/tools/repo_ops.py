from pathlib import Path
from typing import Dict, Any, List

def list_repo(root: str) -> Dict[str, Any]:
    p = Path(root)
    files = [str(f.relative_to(p)) for f in p.rglob("*") if f.is_file()]
    return {"ok": True, "files": files}

def read_file(root: str, relpath: str) -> Dict[str, Any]:
    p = Path(root) / relpath
    if not p.exists(): return {"ok": False, "error": "Not found"}
    return {"ok": True, "content": p.read_text(encoding="utf-8")}

def write_file(root: str, relpath: str, content: str) -> Dict[str, Any]:
    p = Path(root) / relpath
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")
    return {"ok": True, "path": str(p)}

def diff_patch(root: str, changes: List[Dict[str, str]]) -> Dict[str, Any]:
    """
    changes: [{path, before, after}], returns unified diff for audit.
    """
    import difflib
    diffs = {}
    for c in changes:
        before_lines = c["before"].splitlines(keepends=True)
        after_lines = c["after"].splitlines(keepends=True)
        diff = difflib.unified_diff(before_lines, after_lines, fromfile=f"a/{c['path']}", tofile=f"b/{c['path']}")
        diffs[c["path"]] = "".join(diff)
    return {"ok": True, "diffs": diffs}
