import json
import sys


def assess(facts):
    issues = []
    roots = [m for m in facts["mounts"] if m["mount"] == "/"]
    if len(roots) != 1 or roots[0]["size_total"] <= 0:
        issues.append("verify root filesystem")
    elif roots[0]["size_available"] * 10 <= roots[0]["size_total"]:
        issues.append("root space at or below 10%")
    if facts["memtotal_mb"] <= 0 or facts["memfree_mb"] * 20 < facts["memtotal_mb"]:
        issues.append("review free memory and page cache")
    return issues


if __name__ == "__main__":
    findings = assess(json.load(sys.stdin))
    print(json.dumps({"review": findings}))
    sys.exit(int(bool(findings)))
