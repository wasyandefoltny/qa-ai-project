"""Test adapter with representative Codex hook payloads, not a live session."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def invoke(mode, expected, command=""):
    result = subprocess.run([sys.executable, "scripts/codex_guard.py", mode, "--hook"],
                            input=json.dumps({"tool_name": "apply_patch", "tool_input": {
                                "command": command}}), text=True, capture_output=True, cwd=ROOT)
    print(f"{mode}: exit={result.returncode} (expected {expected})")
    print((result.stdout + result.stderr).strip())
    if result.returncode != expected:
        raise RuntimeError(mode)


def main():
    invoke("pre", 2, '+api_key = "FAKE_DEMO_ONLY"')
    invoke("pre", 0, '+key = os.getenv("API_KEY")')
    with tempfile.TemporaryDirectory(dir=ROOT / "tests/ui") as folder:
        path = Path(folder) / "bad_wait.py"
        path.write_text("import time\ntime.sleep(1)\n", encoding="utf-8")
        invoke("post", 2)
    invoke("post", 0)
    with tempfile.TemporaryDirectory(dir=ROOT / "tests/api") as folder:
        (Path(folder) / "test_demo_failure.py").write_text(
            "def test_demo_failure():\n    assert 400 == 201\n", encoding="utf-8")
        invoke("stop", 2)
    invoke("stop", 0)


if __name__ == "__main__":
    main()
