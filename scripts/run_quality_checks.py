import subprocess
import sys

commands = [
    [sys.executable, "-m", "pytest", "tests/unit", "tests/data", "-q"],
    [sys.executable, "scripts/check_secrets.py"],
    [sys.executable, "-m", "rag.evaluate"],
]
for command in commands:
    print("+", " ".join(command), flush=True)
    result = subprocess.run(command)
    if result.returncode:
        raise SystemExit(result.returncode)
