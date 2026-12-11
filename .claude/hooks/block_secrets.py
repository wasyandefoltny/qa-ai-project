import json
import re
import sys

PATTERNS = [
    r"(?i)[\"']?(?:api[_-]?key|access[_-]?token|token|password|secret)[\"']?\s*[:=]\s*[\"'][^\"'\n]{4,}[\"']",
    r"\b(?:AKIA[0-9A-Z]{16}|gh[pousr]_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9_-]{20,})\b",
    r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----",
]


def main():
    data = json.load(sys.stdin)
    tool = data.get("tool_name", "")
    params = data.get("tool_input", {})
    if tool in {"Write", "Edit"}:
        content = params.get("content", "") if tool == "Write" else params.get("new_string", "")
        if any(re.search(pattern, content) for pattern in PATTERNS):
            print("BLOCKED: possible hardcoded secret. Use an environment variable.", file=sys.stderr)
            return 2
    elif tool == "Bash":
        cmd = params.get("command", "")
        if re.search(r"\brm\s+[^\n;]*-[a-zA-Z]*r[a-zA-Z]*f|\bgit\s+reset\s+--hard|\bgit\s+clean\s+-[a-zA-Z]*f", cmd):
            print("BLOCKED: destructive command.", file=sys.stderr)
            return 2
    print("Security guard: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
