from .code_exec import run_code
from .repo_ops import read_file, write_file, list_repo, diff_patch
from .lint import run_lint
from .tests_runner import run_tests
from .search_docs import search_code_docs
from .telemetry_tool import mark_span

registry = {
    "run_code": run_code,
    "read_file": read_file,
    "write_file": write_file,
    "list_repo": list_repo,
    "diff_patch": diff_patch,
    "run_lint": run_lint,
    "run_tests": run_tests,
    "search_code_docs": search_code_docs,
    "mark_span": mark_span,
}

def to_tool_specs(reg: dict):
    """
    Convert our Python functions to generic tool specs for the Foundry Agent Service.
    """
    specs = []
    for name, fn in reg.items():
        specs.append({
            "name": name,
            "description": fn.__doc__ or "",
            "parameters": getattr(fn, "schema", {"type": "object"}),  # optional: attach JSON schema
        })
    return specs
