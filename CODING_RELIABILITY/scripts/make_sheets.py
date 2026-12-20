#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
make_sheets.py -- build the blind sheets for Coder B.

Contested population (census, not a sample)
    family  = studies whose D3 label (Coder A, published table) is N4, N14 or N16   -> 35
    P3      = studies whose pipeline label (Coder A) is P3                          -> 35
    contested = family UNION P3                                                     -> 37
Controls (the other 93 studies):
    --all (default of run_pipeline.py): every study of the corpus is coded. The 93 non-contested studies are
        labelled "control-boundary" when Coder A's pipeline label is P2, P4 or P5 (the other non-linear
        classes, where a confusion with P3 is plausible) and "control-other" when it is P1.
    --fillers N: only N randomly drawn decoys (fixed seed), group "decoy".
Controls are reported separately and are NOT part of the 37.

Outputs (in --out-dir)
    pass1_P_only.csv    for Coder B first: only the P column to fill
    pass2_D3_only.csv   for Coder B after pass 1 is returned and locked: only the D3 column
    AUTHOR_KEY_do_not_share.csv   which rows are contested or decoy, with Coder A's labels
The coder sheets contain no label and no group column. Rows are shuffled with the seed.
"""
import argparse, csv, os, random

FAMILY = {"N4", "N14", "N16"}


def read(path):
    with open(path, newline="", encoding="utf-8-sig") as h:
        return list(csv.DictReader(h))


def write(path, fields, rows):
    with open(path, "w", newline="", encoding="utf-8") as h:
        w = csv.DictWriter(h, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("table")
    ap.add_argument("--all", action="store_true", help="code the whole corpus (controls = all non-contested studies)")
    ap.add_argument("--fillers", type=int, default=12, help="number of random decoys when --all is not used")
    ap.add_argument("--seed", type=int, default=20261218)
    ap.add_argument("--out-dir", default="sheets")
    a = ap.parse_args()

    by = {r["CitationKey"].strip(): r for r in read(a.table) if (r.get("CitationKey") or "").strip()}
    family = {k for k, r in by.items() if r["D3"].strip() in FAMILY}
    p3 = {k for k, r in by.items() if r["P"].strip() == "P3"}
    contested = sorted(family | p3)
    pool = sorted(set(by) - set(contested))
    rng = random.Random(a.seed)
    fillers = [] if a.all else sorted(rng.sample(pool, min(a.fillers, len(pool))))
    batch = contested + (pool if a.all else fillers)
    print(f"family={len(family)} P3={len(p3)} overlap={len(family & p3)} contested={len(contested)} "
          f"controls={len(batch) - len(contested)} sheet rows={len(batch)} (seed {a.seed})")

    os.makedirs(a.out_dir, exist_ok=True)

    def sheet(col):
        order = batch[:]
        rng.shuffle(order)
        return [{"n": i, "System": by[k]["System"], "CitationKey": k, "StudyFile": "", "Coder": "",
                 col: "", "Notes": ""} for i, k in enumerate(order, 1)]

    write(os.path.join(a.out_dir, "pass1_P_only.csv"),
          ["n", "System", "CitationKey", "StudyFile", "Coder", "P_pipeline", "Notes"], sheet("P_pipeline"))
    write(os.path.join(a.out_dir, "pass2_D3_only.csv"),
          ["n", "System", "CitationKey", "StudyFile", "Coder", "D3_navigation", "Notes"], sheet("D3_navigation"))
    key = []
    for k in batch:
        if k in contested:
            g = ("family+P3" if k in family and k in p3 else "family only" if k in family else "P3 only")
        elif a.all:
            g = "control-boundary" if by[k]["P"].strip() in {"P2", "P4", "P5"} else "control-other"
        else:
            g = "decoy"
        key.append({"CitationKey": k, "System": by[k]["System"], "group": g,
                    "A_D3": by[k]["D3"], "A_P": by[k]["P"]})
    write(os.path.join(a.out_dir, "AUTHOR_KEY_do_not_share.csv"),
          ["CitationKey", "System", "group", "A_D3", "A_P"], sorted(key, key=lambda r: r["CitationKey"]))


if __name__ == "__main__":
    main()
