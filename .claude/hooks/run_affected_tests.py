import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]


def main():
    if "--all" not in sys.argv:
        json.load(sys.stdin)
    checks = [
        [sys.executable, str(ROOT / ".claude/hooks/lint_and_check.py"), "--all"],
        [sys.executable, "-m", "pytest", "-q"],
    ]
    for cmd in checks:
        try:
            result = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=100)
        except subprocess.TimeoutExpired:
            print("BLOCKED: verification timed out", file=sys.stderr)
            return 2
        output = result.stdout + result.stderr
        if result.returncode:
            print("BLOCKED: verification failed.\n" + output, file=sys.stderr)
            return 2
        print(output, end="")
    print("Verification guard: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
