from pathlib import Path
import re
import sys

PATTERNS = [
    re.compile(r"(?i)(api[_-]?key|secret|password|token)\s*[:=]\s*(?!os\.(getenv|environ))['\"]?[^\s'\"]{8,}"),
    re.compile(r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----"),
]
SKIP = {".git", ".venv", "__pycache__", "reports"}

def main():
    findings = []
    for path in Path(".").rglob("*"):
        if not path.is_file() or any(part in SKIP for part in path.parts):
            continue
        if path.suffix.lower() in {".png", ".jpg", ".jpeg", ".pdf", ".pyc"}:
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for pattern in PATTERNS:
            if pattern.search(content) and path.name != ".env.example":
                findings.append(str(path))
                break
    if findings:
        print("Potential secret-like content found:", *findings, sep="\n- ")
        return 1
    print("No obvious secret patterns found.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
