import ast
import importlib.util
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]


def check(path):
    try:
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    except (SyntaxError, OSError, UnicodeError) as exc:
        return [f"{path.name}: {exc}"]
    errors = []
    rel = path.relative_to(ROOT).as_posix()
    if rel.startswith(("tests/ui/", "pages/")):
        time_names = {"time"}
        sleep_names = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                time_names.update(a.asname or a.name for a in node.names if a.name == "time")
            if isinstance(node, ast.ImportFrom) and node.module == "time":
                sleep_names.update(a.asname or a.name for a in node.names if a.name == "sleep")
        for node in ast.walk(tree):
            if not isinstance(node, ast.Call):
                continue
            f = node.func
            if ((isinstance(f, ast.Attribute) and f.attr == "sleep"
                 and isinstance(f.value, ast.Name) and f.value.id in time_names)
                    or (isinstance(f, ast.Name) and f.id in sleep_names)):
                errors.append(f"{rel}:{node.lineno}: time.sleep is forbidden in UI; use WebDriverWait")
    return errors


def main():
    if "--all" in sys.argv:
        paths = [p for base in ("tests", "pages", "qa_app", ".claude/hooks", "scripts")
                 for p in (ROOT / base).rglob("*.py")]
    else:
        payload = json.load(sys.stdin)
        path = Path(payload.get("tool_input", {}).get("file_path", ""))
        if not path.is_absolute():
            path = ROOT / path
        path = path.resolve()
        if not path.is_relative_to(ROOT) or path.suffix != ".py":
            return 0
        paths = [path]
    errors = [error for path in paths for error in check(path)]
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 2
    if paths and importlib.util.find_spec("ruff") is not None:
        result = subprocess.run([sys.executable, "-m", "ruff", "check", *map(str, paths)], cwd=ROOT)
        if result.returncode:
            return 2
    elif paths:
        print("Ruff unavailable: ran built-in AST static checks only.")
    print("Static quality guard: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
