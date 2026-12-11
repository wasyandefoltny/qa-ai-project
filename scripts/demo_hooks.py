"""Exercise hook scripts with Claude-compatible JSON input."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
HOOKS = ROOT / ".claude/hooks"


def run(name, payload, expected):
    result = subprocess.run([sys.executable, str(HOOKS / name)], input=json.dumps(payload),
                            text=True, capture_output=True, cwd=ROOT)
    print(f"{name}: exit={result.returncode} (expected {expected})")
    print((result.stdout + result.stderr).strip())
    if result.returncode != expected:
        raise RuntimeError(f"Unexpected hook result: {name}")


def main():
    run("block_secrets.py", {"tool_name": "Write", "tool_input": {
        "file_path": "tests/api/test_example.py", "content": 'api_key = "FAKE_DEMO_ONLY"'}}, 2)
    run("block_secrets.py", {"tool_name": "Write", "tool_input": {
        "file_path": "tests/api/test_example.py", "content": 'import os\nkey = os.getenv("API_KEY")'}}, 0)
    with tempfile.TemporaryDirectory(dir=ROOT / "tests/ui") as folder:
        path = Path(folder) / "bad_locator.py"
        path.write_text("import time\ntime.sleep(1)\n", encoding="utf-8")
        run("lint_and_check.py", {"tool_name": "Edit", "tool_input": {"file_path": str(path)}}, 2)
        path.write_text("def wait_for_element():\n    return True\n", encoding="utf-8")
        run("lint_and_check.py", {"tool_name": "Edit", "tool_input": {"file_path": str(path)}}, 0)
    with tempfile.TemporaryDirectory(dir=ROOT / "tests/api") as folder:
        path = Path(folder) / "test_demo_failure.py"
        path.write_text("def test_demo_failure():\n    assert 400 == 201\n", encoding="utf-8")
        run("run_affected_tests.py", {"hook_event_name": "Stop", "stop_hook_active": False}, 2)
    run("run_affected_tests.py", {"hook_event_name": "Stop", "stop_hook_active": False}, 0)


if __name__ == "__main__":
    main()
