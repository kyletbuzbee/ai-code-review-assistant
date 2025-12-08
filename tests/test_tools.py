import pytest
from agent.tools.code_exec import run_code
from agent.tools.repo_ops import read_file, write_file
from agent.tools.lint import run_lint
from agent.tools.tests_runner import run_tests

def test_run_code_python():
    result = run_code("python", "print('hello')")
    assert result["ok"] == True
    assert "hello" in result["stdout"]

def test_repo_ops(tmp_path):
    # Test write and read
    test_file = tmp_path / "test.txt"
    write_file(str(tmp_path), "test.txt", "content")
    result = read_file(str(tmp_path), "test.txt")
    assert result["ok"] == True
    assert result["content"] == "content"

# Add more tests as needed
def test_code_exec_timeout():
    result = run_code("python", "import time; time.sleep(5)", timeout_sec=1)
    assert result["ok"] == False  # Should timeout
