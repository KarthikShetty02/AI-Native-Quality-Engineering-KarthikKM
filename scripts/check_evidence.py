from pathlib import Path
import sys
import xml.etree.ElementTree as ET

def main():
    if len(sys.argv) != 2:
        print("Usage: python scripts/check_evidence.py reports/junit.xml")
        return 2
    path = Path(sys.argv[1])
    if not path.exists():
        print(f"Evidence file missing: {path}")
        return 1
    root = ET.parse(path).getroot()
    tests = int(root.attrib.get("tests", "0"))
    failures = int(root.attrib.get("failures", "0"))
    errors = int(root.attrib.get("errors", "0"))
    print(f"tests={tests}, failures={failures}, errors={errors}")
    return 0 if tests > 0 and failures == 0 and errors == 0 else 1

if __name__ == "__main__":
    raise SystemExit(main())
