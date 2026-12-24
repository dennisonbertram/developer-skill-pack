#!/usr/bin/env python3
"""Check that a Shipper spec folder is complete and consistent.

Usage: check_spec.py <spec folder>   (or --self-test)
"""
import csv
import re
import sys
import tempfile
from pathlib import Path
from urllib.parse import unquote

FILES = ["SPEC.md", "brief.md", "research.md", "scope.md", "decisions.md",
         "design.md", "prd.md", "architecture.md", "build-plan.md", "trace.csv",
         "docs/ux-paths/catalog.md", "prototype/README.md"]
COLUMNS = {"story": ("STORY", "docs/ux-paths/catalog.md"),
           "views": ("VIEW", "prd.md"),
           "requirements": ("REQ", "prd.md"),
           "tests": ("TEST", "prd.md"),
           "steps": ("STEP", "build-plan.md")}


def read(path):
    """File text without fenced code, so examples do not count as content."""
    return re.sub(r"^(```+|~~~+).*?^\1[^\n]*$", "", path.read_text("utf-8"), flags=re.M | re.S)


def check(root):
    root = root.resolve()
    missing = [f"missing file: {f}" for f in FILES if not (root / f).is_file()]
    if missing:
        return missing
    problems = []

    defined, used = {}, {c: set() for c in COLUMNS}
    for col, (prefix, name) in COLUMNS.items():
        ids = re.findall(rf"^#+\s+({prefix}-\d+)\b", read(root / name), re.M)
        defined[col] = set(ids)
        if not ids:
            problems.append(f"{name}: no {prefix} headings")
        problems += [f"{name}: {i} is defined more than once"
                     for i in sorted(defined[col]) if ids.count(i) > 1]

    # Text of each build step, from its heading to the next one.
    parts = re.split(r"^#+\s+(STEP-\d+)\b", read(root / "build-plan.md"), flags=re.M)
    step_reqs = {}
    for step, body in zip(parts[1::2], parts[2::2]):
        line = re.search(r"^\*\*Requirements\*\*:(.*)$", body, re.M)
        step_reqs[step] = set(re.findall(r"REQ-\d+", line[1])) if line else set()

    stories = []
    with open(root / "trace.csv", newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != list(COLUMNS):
            return problems + [f"trace.csv: header must be {','.join(COLUMNS)}"]
        for row in reader:
            where = f"trace.csv line {reader.line_num}"
            if None in row:
                problems.append(f"{where}: too many columns")
            story = (row["story"] or "").strip()
            whole_product = story == "ALL"
            if not whole_product:
                if story in stories or ";" in story:
                    problems.append(f"{where}: use exactly one row per story")
                stories.append(story)
            planned = set().union(*(step_reqs.get(i.strip(), set())
                                    for i in (row["steps"] or "").split(";")))
            problems += [f"{where}: {i} is not listed in this row's build steps"
                         for i in re.findall(r"REQ-\d+", row["requirements"] or "")
                         if i in defined["requirements"] and i not in planned]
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
        for link in re.findall(r"\]\(<?((?:[^()\s]|\([^()\s]*\))+)", read(path)):
            target = unquote(link.split("#")[0])
            if not target or re.match(r"(https?|mailto):", target, re.I):
                continue
            full = (path.parent / target).resolve()
            if not full.is_relative_to(root):
                problems.append(f"{name}: link leaves the spec folder: {link}")
            elif not full.exists():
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
        (root / "prd.md").write_text("```\n### REQ-005: example\n```\n### VIEW-01: A\n### REQ-001: A\n### TEST-001: A\n")
        (root / "build-plan.md").write_text("### STEP-01: A\n**Requirements**: REQ-001\n")
        header = "story,views,requirements,tests,steps\n"
        good = header + "STORY-001,VIEW-01,REQ-001,TEST-001,STEP-01\nALL,,REQ-001,TEST-001,STEP-01\n"
        (root / "trace.csv").write_text(good)
        assert check(root) == [], check(root)
        (root / "trace.csv").write_text(header + "STORY-001,,REQ-009,TEST-001,STEP-01\n")
        (root / "SPEC.md").write_text("[gone](gone.md) [out](../other.md)\n")
        found = "\n".join(check(root))
        for expected in ("views is empty", "REQ-009 is not defined", "REQ-001 is never used",
                         "VIEW-01 is never used", "broken link gone.md", "leaves the spec folder"):
            assert expected in found, (expected, found)
        (root / "trace.csv").write_text(good + "STORY-001,VIEW-01,REQ-001,TEST-001,STEP-01,extra\n")
        (root / "build-plan.md").write_text("### STEP-01: A\n**Requirements**: none\n")
        found = "\n".join(check(root))
        for expected in ("one row per story", "too many columns", "not listed in this row"):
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
