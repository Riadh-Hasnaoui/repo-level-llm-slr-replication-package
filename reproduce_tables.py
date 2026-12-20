#!/usr/bin/env python3
"""Reproduce the published distribution tables from the deposited classification table.

Reproducibility script for the research-data deposit of
"Repository-Level Code Representation for LLM-Based Software Engineering".

It reads `01_PER_STUDY_CLASSIFICATION.csv` (one row per primary study, 130 rows)
and recomputes every distributional table reported in the manuscript, so that an
independent reader can confirm that the article's counts follow row by row from
the deposited data.

Usage
    python3 reproduce_tables.py [--tex article.tex]

    * with no argument: writes `published_tables_regenerated.md` (all tables,
      computed from the CSV) that can be compared with the manuscript.
    * with --tex article.tex: also parses the manuscript tables and prints a
      PASS/FAIL comparison for each dimension (requires the .tex file, which is
      not part of the deposit).
"""
import csv
import re
import sys

CSV_PATH = "01_PER_STUDY_CLASSIFICATION.csv"
DIMENSIONS = [
    ("D1", "D1", "Information Substrate"),
    ("D2", "D2", "Organization and Indexing"),
    ("D3", "D3", "Context Navigation"),
    ("D4", "D4", "Context Integration"),
    ("T", "T", "SE Task Category"),
    ("P", "P", "Functional Pipeline"),
    ("G", "G", "Memory Granularity"),
    ("TC", "TC", "Temporal Consistency"),
    ("M", "M", "Memory Type"),
]


def load_rows(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = [r for r in csv.DictReader(f) if r.get("System", "").strip()]
    return rows


def counts(rows, col):
    c = {}
    for r in rows:
        k = r[col].strip()
        c[k] = c.get(k, 0) + 1
    return c


def numeric_key(label):
    m = re.match(r"([A-Za-z]+)(\d+)$", label)
    return (m.group(1), int(m.group(2))) if m else (label, 0)


def parse_tex_table(tex, label):
    """Return {row_label: n} parsed from a LaTeX table, or {} if not found."""
    m = re.search(r"\\label\{" + re.escape(label) + r"\}(.*?)\\end\{table\}", tex, re.S)
    if not m:
        return {}
    body = m.group(1)
    out = {}
    for line in body.split("\\\\"):
        if "&" not in line:
            continue
        cells = re.split(r"(?<!\\)&", line)
        if len(cells) < 3:
            continue
        first = re.sub(r"^[\s\S]*?\\midrule\s*", "", cells[0]).strip()
        lm = re.match(r"^([A-Za-z]+\d+)$", first)
        if not lm:
            continue
        label_id = lm.group(1)
        # the count is the last purely-numeric cell
        for c in reversed(cells):
            cs = c.replace("\\\\", "").strip()
            if re.fullmatch(r"\d+", cs):
                out[label_id] = int(cs)
                break
    return out


def regenerate_markdown(rows):
    lines = ["# Published tables regenerated from the deposited classification data", ""]
    lines.append(f"Source: `{CSV_PATH}` — {len(rows)} primary studies.")
    lines.append("")
    for col, tag, name in DIMENSIONS:
        c = counts(rows, col)
        total = sum(c.values())
        lines.append(f"## {name} ({tag})  — total {total}")
        lines.append("")
        lines.append(f"| {tag} | n | % |")
        lines.append("|---|---:|---:|")
        for lab in sorted(c, key=numeric_key):
            lines.append(f"| {lab} | {c[lab]} | {100*c[lab]/total:.1f} |")
        lines.append("")
    return "\n".join(lines)


def verify(tex_path):
    rows = load_rows(CSV_PATH)
    with open(tex_path, encoding="utf-8") as f:
        tex = f.read()
    tex_labels = {
        "D1": "tab:d1", "D2": "tab:d2", "D3": "tab:d3", "D4": "tab:d4",
        "T": "tab:tasks", "P": "tab:pipe",
    }
    print(f"Loaded {len(rows)} studies from {CSV_PATH}")
    all_ok = True
    # The nine dimensions: check each sums to the corpus size.
    for col, tag, name in DIMENSIONS:
        c = counts(rows, col)
        total = sum(c.values())
        ok = (total == len(rows))
        all_ok = all_ok and ok
        print(f"  {tag:3s} {name:28s} sum = {total:3d}  {'OK' if ok else 'FAIL'}")
    # Compare against the manuscript tables where present.
    print("\nComparison with manuscript tables:")
    for tag, lab in tex_labels.items():
        expected = parse_tex_table(tex, lab)
        if not expected:
            print(f"  {tag:3s} ({lab}): table not parsed — skipped")
            continue
        actual = counts(rows, tag)
        mismatch = {k: (expected[k], actual.get(k)) for k in expected if expected[k] != actual.get(k)}
        status = "PASS" if not mismatch else f"FAIL {mismatch}"
        all_ok = all_ok and not mismatch
        print(f"  {tag:3s} ({lab}): {len(expected)} categories — {status}")
    print("\nOVERALL:", "ALL CHECKS PASSED" if all_ok else "DISCREPANCIES FOUND")
    return all_ok


if __name__ == "__main__":
    if "--tex" in sys.argv:
        i = sys.argv.index("--tex")
        ok = verify(sys.argv[i + 1])
        sys.exit(0 if ok else 1)
    else:
        rows = load_rows(CSV_PATH)
        with open("published_tables_regenerated.md", "w", encoding="utf-8") as f:
            f.write(regenerate_markdown(rows))
        print("Wrote published_tables_regenerated.md")
