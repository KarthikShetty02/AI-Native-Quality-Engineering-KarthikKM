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
    # pytest writes <testsuites> as the root with the counts on each <testsuite> child.
    suites = [root] if root.tag == "testsuite" else root.findall("testsuite")
    tests = sum(int(s.attrib.get("tests", "0")) for s in suites)
    failures = sum(int(s.attrib.get("failures", "0")) for s in suites)
    errors = sum(int(s.attrib.get("errors", "0")) for s in suites)
    print(f"tests={tests}, failures={failures}, errors={errors}")
    return 0 if tests > 0 and failures == 0 and errors == 0 else 1

if __name__ == "__main__":
    raise SystemExit(main())
