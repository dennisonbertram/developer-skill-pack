#!/usr/bin/env python3
"""Check that a Shipper spec folder is complete and consistent.

Usage: check_spec.py <spec folder>   (or --self-test)
"""
import csv
import re
import sys
import tempfile
from pathlib import Path

FILES = ["SPEC.md", "brief.md", "research.md", "scope.md", "decisions.md",
         "design.md", "prd.md", "architecture.md", "build-plan.md", "trace.csv",
         "docs/ux-paths/catalog.md", "prototype/README.md"]
COLUMNS = {"story": ("STORY", "docs/ux-paths/catalog.md"),
           "views": ("VIEW", "prd.md"),
           "requirements": ("REQ", "prd.md"),
           "tests": ("TEST", "prd.md"),
           "steps": ("STEP", "build-plan.md")}


def check(root):
    missing = [f"missing file: {f}" for f in FILES if not (root / f).is_file()]
    if missing:
        return missing
    problems = []

    defined, used = {}, {c: set() for c in COLUMNS}
    for col, (prefix, name) in COLUMNS.items():
        ids = re.findall(rf"^#+\s+({prefix}-\d+)\b", (root / name).read_text("utf-8"), re.M)
        defined[col] = set(ids)
        if not ids:
            problems.append(f"{name}: no {prefix} headings")
        problems += [f"{name}: {i} is defined more than once"
                     for i in sorted(defined[col]) if ids.count(i) > 1]

    with open(root / "trace.csv", newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != list(COLUMNS):
            return problems + [f"trace.csv: header must be {','.join(COLUMNS)}"]
        for row in reader:
            where = f"trace.csv line {reader.line_num}"
            whole_product = (row["story"] or "").strip() == "ALL"
            for col in COLUMNS:
                if col == "story" and whole_product:
                    continue
                ids = [i.strip() for i in (row[col] or "").split(";") if i.strip()]
                if not ids and not (col == "views" and whole_product):
                    problems.append(f"{where}: {col} is empty")
                used[col].update(ids)
                problems += [f"{where}: {i} is not defined in {COLUMNS[col][1]}"
                             for i in ids if i not in defined[col]]
    for col in COLUMNS:
        problems += [f"trace.csv: {i} is never used" for i in sorted(defined[col] - used[col])]

    for name in (f for f in FILES if f.endswith(".md")):
        path = root / name
        for link in re.findall(r"\]\(([^)\s]+)", path.read_text("utf-8")):
            target = link.split("#")[0]
            if target and not re.match(r"[a-z][a-z0-9+.-]*:", target, re.I) \
                    and not (path.parent / target).exists():
                problems.append(f"{name}: broken link {link}")
    return problems


def self_test():
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        for f in FILES:
            (root / f).parent.mkdir(parents=True, exist_ok=True)
            (root / f).write_text("x\n")
        (root / "SPEC.md").write_text("[PRD](prd.md#goals) [web](https://example.com)\n")
        (root / "docs/ux-paths/catalog.md").write_text("## STORY-001: A\n")
        (root / "prd.md").write_text("### VIEW-01: A\n### REQ-001: A\n### TEST-001: A\n")
        (root / "build-plan.md").write_text("### STEP-01: A\n")
        header = "story,views,requirements,tests,steps\n"
        good = header + "STORY-001,VIEW-01,REQ-001,TEST-001,STEP-01\nALL,,REQ-001,TEST-001,STEP-01\n"
        (root / "trace.csv").write_text(good)
        assert check(root) == [], check(root)
        (root / "trace.csv").write_text(header + "STORY-001,,REQ-009,TEST-001,STEP-01\n")
        (root / "SPEC.md").write_text("[gone](gone.md)\n")
        found = "\n".join(check(root))
        for expected in ("views is empty", "REQ-009 is not defined", "REQ-001 is never used",
                         "VIEW-01 is never used", "broken link gone.md"):
            assert expected in found, (expected, found)
        (root / "prd.md").unlink()
        assert check(root) == ["missing file: prd.md"]
    print("self-test passed")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] == "--self-test":
        self_test()
        sys.exit()
    result = check(Path(sys.argv[1]).expanduser())
    print("\n".join(result) if result else "Spec is consistent.")
    sys.exit(bool(result))
