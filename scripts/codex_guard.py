"""Codex hook adapter: pre-tool security, post-tool lint, Stop verification."""
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
HOOKS = ROOT / ".claude/hooks"


def run_script(name, args=(), payload=None):
    return subprocess.run([sys.executable, str(HOOKS / name), *args],
                          input=json.dumps(payload or {}), text=True,
                          capture_output=True, cwd=ROOT, timeout=120)


def main():
    mode = sys.argv[1]
    hook = "--hook" in sys.argv
    payload = json.load(sys.stdin) if hook or mode == "pre" else {}
    if mode == "pre":
        command = payload.get("tool_input", {}).get("command", "")
        if re.search(r"(?i)\b(?:Remove-Item|del|erase)\b[^\n]*(?:-Recurse|-Force|/s|/q)", command):
            print("BLOCKED: destructive shell command", file=sys.stderr)
            return 2
        results = [run_script("block_secrets.py", payload={"tool_name": "Write",
                   "tool_input": {"content": command}}),
                   run_script("block_secrets.py", payload={"tool_name": "Bash",
                   "tool_input": {"command": command}})]
    elif mode == "post":
        results = [run_script("lint_and_check.py", ["--all"])]
    elif mode == "stop":
        results = [run_script("run_affected_tests.py", ["--all"])]
    else:
        raise ValueError(mode)
    failed = [r for r in results if r.returncode]
    if failed:
        print("\n".join(r.stderr or r.stdout for r in failed), file=sys.stderr)
        return 2
    if hook:
        print(json.dumps({"systemMessage": f"QA {mode}: OK"}))
    else:
        print("\n".join(r.stdout.strip() for r in results))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
        print(f"QA guard failed: {type(exc).__name__}", file=sys.stderr)
        sys.exit(2)
