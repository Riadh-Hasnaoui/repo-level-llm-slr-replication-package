#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
compute_kappa_v2.py -- inter-coder agreement for the double-coded sample.

Usage
    python compute_kappa_v2.py CODER_B.csv GOLD.csv --table CLASSIFICATION_TABLE.csv
    python compute_kappa_v2.py CODER_B.csv GOLD.csv --table TABLE.csv --pair N4,P3 --out-dir results
    python compute_kappa_v2.py --selftest

CODER_B.csv   sheet filled by the second, independent coder
GOLD.csv      sheet with the first coder's labels
--table       full study-level classification table (columns CitationKey, D1, D3, P).
              Optional but recommended: it enables checks 1 and 5 below.

What it reports
    1. Consistency check: the GOLD labels must equal the published table.
    2. Per dimension (D1, D3, P): raw agreement, Cohen's kappa, bootstrap 95% CI,
       Landis & Koch band for the point estimate AND for the CI lower bound,
       and Gwet's AC1 (less sensitive to rare categories than kappa).
    3. Per-category agreement (how often both coders used a label, and how often
       they agreed on it): kappa alone hides weak categories.
    4. Contingency table for a pair of labels (default N4 x P3), for each coder
       and across coders. This describes the co-occurrence of two labels; it does
       NOT show that the two dimensions are independent.
    5. Sample vs corpus: how each label in the double-coded sample compares with
       the number expected if the sample were a simple random draw
       (hypergeometric upper-tail p-value, no multiplicity correction).
       The script does not draw a sample and cannot prove how it was drawn.
    6. Pre-adjudication agreement only. Disagreements are written to a CSV with an
       empty `adjudicated_label` column to be filled after discussion.

Standard library only. The script never writes or modifies a coder sheet.
"""

import argparse
import csv
import os
import random
import re
import sys
from collections import Counter
from math import comb

DIMENSIONS = [
    # (sheet column, table column, label, validation pattern)
    ("D1_substrate",  "D1", "D1 Information substrate", re.compile(r"^L(?:[1-9]|1[0-4])$")),
    ("D3_navigation", "D3", "D3 Context navigation",    re.compile(r"^N(?:[1-9]|1[0-8])$")),
    ("P_pipeline",    "P",  "P  Pipeline class",        re.compile(r"^P[1-5]$")),
]


# ----------------------------------------------------------------- statistics
def landis_koch_band(k):
    if k is None:
        return "n/a"
    if k < 0.00:
        return "poor (below chance)"
    if k < 0.21:
        return "slight"
    if k < 0.41:
        return "fair"
    if k < 0.61:
        return "moderate"
    if k < 0.81:
        return "substantial"
    return "almost perfect"


def cohen_kappa(a, b):
    """Return (observed agreement, kappa); kappa is None when undefined."""
    n = len(a)
    if n == 0:
        return 0.0, None
    p_o = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    p_e = sum((ca[c] / n) * (cb[c] / n) for c in set(ca) | set(cb))
    if abs(1.0 - p_e) < 1e-12:
        return p_o, None
    return p_o, (p_o - p_e) / (1.0 - p_e)


def gwet_ac1(a, b):
    """Gwet's AC1 for two raters and nominal categories.
    q = number of categories observed in either sheet."""
    n = len(a)
    if n == 0:
        return None
    cats = sorted(set(a) | set(b))
    q = len(cats)
    if q < 2:
        return None
    p_o = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    pi = [((ca[c] + cb[c]) / (2.0 * n)) for c in cats]
    p_e = sum(p * (1.0 - p) for p in pi) / (q - 1)
    if abs(1.0 - p_e) < 1e-12:
        return None
    return (p_o - p_e) / (1.0 - p_e)


def bootstrap_ci(a, b, n_boot, seed):
    """Percentile 95% CI of kappa, resampling studies with replacement."""
    rng = random.Random(seed)
    n = len(a)
    values = []
    for _ in range(n_boot):
        idx = [rng.randrange(n) for _ in range(n)]
        _, k = cohen_kappa([a[i] for i in idx], [b[i] for i in idx])
        if k is not None:
            values.append(k)
    if len(values) < max(10, n_boot // 2):
        return None
    values.sort()
    lo = values[int(0.025 * (len(values) - 1))]
    hi = values[int(round(0.975 * (len(values) - 1)))]
    return lo, hi


def hypergeom_upper(N, K, n, k):
    """P(X >= k) when drawing n items from N containing K marked items."""
    total = comb(N, n)
    return sum(comb(K, i) * comb(N - K, n - i) for i in range(k, min(K, n) + 1)) / total


def hypergeom_lower(N, K, n, k):
    """P(X <= k)."""
    total = comb(N, n)
    return sum(comb(K, i) * comb(N - K, n - i) for i in range(0, k + 1)) / total


# ------------------------------------------------------------------------ io
def read_sheet(path):
    with open(path, newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        rows = list(reader)
        columns = reader.fieldnames or []
    if "CitationKey" not in columns:
        sys.exit(f"ERROR: {path} has no CitationKey column.")
    keyed = {}
    for row in rows:
        key = (row.get("CitationKey") or "").strip()
        if not key:
            continue
        if key in keyed:
            sys.exit(f"ERROR: duplicate CitationKey in {path}: {key}")
        keyed[key] = row
    return keyed, columns


def write_csv(path, fieldnames, rows):
    with open(path, "w", newline="", encoding="utf-8") as h:
        writer = csv.DictWriter(h, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def fmt(k):
    return "undefined" if k is None else f"{k:.3f}"


# ------------------------------------------------------------------ selftest
def selftest():
    a = ["y"] * 20 + ["y"] * 5 + ["n"] * 10 + ["n"] * 15
    b = ["y"] * 20 + ["n"] * 5 + ["y"] * 10 + ["n"] * 15
    p_o, k = cohen_kappa(a, b)
    assert abs(p_o - 0.70) < 1e-9 and abs(k - 0.40) < 1e-9, (p_o, k)
    p_o, k = cohen_kappa(list("abcabc"), list("abcabc"))
    assert p_o == 1.0 and abs(k - 1.0) < 1e-9
    assert cohen_kappa(["x"] * 5, ["x"] * 5)[1] is None
    ci = bootstrap_ci(a, b, 2000, 1)
    assert ci is not None and ci[0] < 0.40 < ci[1], ci
    assert bootstrap_ci(a, b, 2000, 1) == ci
    # Gwet AC1 on the textbook table: p_o = 0.70, pi_y = 0.55, pi_n = 0.45,
    # p_e = 2 * 0.55 * 0.45 = 0.495 -> AC1 = 0.205 / 0.505
    assert abs(gwet_ac1(a, b) - 0.205 / 0.505) < 1e-9
    assert abs(gwet_ac1(list("abcabc"), list("abcabc")) - 1.0) < 1e-9
    # hypergeometric: P(X>=0) = 1; drawing all items gives X = K
    assert abs(hypergeom_upper(10, 4, 3, 0) - 1.0) < 1e-12
    assert abs(hypergeom_upper(10, 4, 10, 4) - 1.0) < 1e-12
    assert abs(hypergeom_upper(10, 4, 3, 4)) < 1e-12
    assert abs(hypergeom_lower(10, 4, 3, 3) - 1.0) < 1e-12
    print("Self-test passed: kappa = 0.400, perfect agreement = 1.000, undefined case, "
          "bootstrap reproducible, Gwet AC1, hypergeometric tails.")


# ---------------------------------------------------------------------- main
def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("coder_b", nargs="?", help="sheet filled by the second coder")
    ap.add_argument("gold", nargs="?", help="sheet with the first coder's labels")
    ap.add_argument("--table", help="full classification table (CitationKey, D1, D3, P)")
    ap.add_argument("--pair", default="N4,P3",
                    help="two labels for the contingency table, D3 label then P label (default N4,P3)")
    ap.add_argument("--boot", type=int, default=5000, help="bootstrap resamples (default 5000)")
    ap.add_argument("--seed", type=int, default=20260101, help="bootstrap seed (default 20260101)")
    ap.add_argument("--out-dir", default=".", help="folder for the output CSV files")
    ap.add_argument("--selftest", action="store_true", help="check the statistics on known values")
    args = ap.parse_args()

    if args.selftest:
        selftest()
        return
    if not args.coder_b or not args.gold:
        ap.print_help()
        sys.exit(1)

    coder_b, cols_b = read_sheet(args.coder_b)
    coder_a, cols_a = read_sheet(args.gold)
    if set(coder_a) != set(coder_b):
        sys.exit("ERROR: the sheets do not cover the same studies.\n"
                 f"  only in GOLD: {sorted(set(coder_a) - set(coder_b))}\n"
                 f"  only in Coder B sheet: {sorted(set(coder_b) - set(coder_a))}")
    keys = sorted(coder_a)
    n = len(keys)

    dims = [d for d in DIMENSIONS if d[0] in cols_a and d[0] in cols_b]
    if not dims:
        sys.exit("ERROR: no common dimension column found in the two sheets.")

    # --- validation: refuse to compute on blank or invalid cells ---
    problems = []
    for field, _, _, pattern in dims:
        for who, sheet in (("GOLD", coder_a), ("Coder B", coder_b)):
            for key in keys:
                value = (sheet[key].get(field) or "").strip()
                if not value:
                    problems.append(f"{who}: blank {field} for {key}")
                elif not pattern.match(value):
                    problems.append(f"{who}: invalid {field} '{value}' for {key}")
    if problems:
        print("ERROR: the sheets are not ready; nothing was computed.")
        for line in problems[:40]:
            print("  -", line)
        if len(problems) > 40:
            print(f"  ... and {len(problems) - 40} more")
        sys.exit(1)

    labels = {f: ([coder_a[k][f].strip() for k in keys], [coder_b[k][f].strip() for k in keys])
              for f, _, _, _ in dims}

    # --- optional corpus table ---
    corpus = None
    if args.table:
        corpus, cols_t = read_sheet(args.table)
        missing_cols = [t for _, t, _, _ in dims if t not in cols_t]
        if missing_cols:
            sys.exit(f"ERROR: {args.table} lacks column(s): {', '.join(missing_cols)}")
        absent = [k for k in keys if k not in corpus]
        if absent:
            sys.exit(f"ERROR: studies absent from the classification table: {absent}")

    sep = "=" * 74
    print()
    print(sep)
    print("  Inter-coder agreement")
    print(f"  Coder A (GOLD) : {args.gold}")
    print(f"  Coder B        : {args.coder_b}")
    print(f"  Double-coded studies : {n}" +
          (f"  ({100 * n / len(corpus):.1f}% of {len(corpus)} in the table)" if corpus else ""))
    print(sep)

    if all(x == y for f in labels for x, y in zip(*labels[f])):
        print("\n  [WARNING] Coder B's labels are IDENTICAL to GOLD in every dimension.")
        print("  Do not report these values unless Coder B coded without access to GOLD.")

    # --- check 1: GOLD vs published table ---
    if corpus:
        mism = []
        for field, tcol, _, _ in dims:
            for k in keys:
                if coder_a[k][field].strip() != (corpus[k][tcol] or "").strip():
                    mism.append((k, field, coder_a[k][field].strip(), corpus[k][tcol]))
        print("\n  Check 1 - GOLD labels vs published classification table")
        if mism:
            print(f"  [WARNING] {len(mism)} label(s) differ from the table:")
            for k, f, g, t in mism:
                print(f"    {k:<32} {f:<14} GOLD={g}  table={t}")
        else:
            print(f"  OK: all {n} x {len(dims)} GOLD labels equal the published table.")
            print("  Note: this means every disagreement was resolved in favour of Coder A's")
            print("  label, or that the table was never changed after adjudication. State this.")

    # --- per dimension ---
    results, disagreements, cat_rows = [], [], []
    for field, _, label, _ in dims:
        a, b = labels[field]
        p_o, kappa = cohen_kappa(a, b)
        ci = bootstrap_ci(a, b, args.boot, args.seed) if kappa is not None else None
        ac1 = gwet_ac1(a, b)
        agree_n = sum(x == y for x, y in zip(a, b))
        band = landis_koch_band(kappa)
        band_lo = landis_koch_band(ci[0]) if ci else "n/a"
        ci_text = f"[{ci[0]:.3f}, {ci[1]:.3f}]" if ci else "n/a"
        print(f"\n  {label}")
        print("  " + "-" * 68)
        print(f"  Raw agreement : {100 * p_o:.1f}%  ({agree_n}/{n})")
        print(f"  Cohen's kappa : {fmt(kappa)}  ({band})")
        print(f"  95% bootstrap CI ({args.boot} resamples, seed {args.seed}) : {ci_text}"
              f"  (lower bound: {band_lo})")
        print(f"  Gwet's AC1    : {fmt(ac1)}")
        print(f"  Labels used (Coder A / Coder B) : {len(set(a))} / {len(set(b))}")
        bad = [(k, x, y) for k, x, y in zip(keys, a, b) if x != y]
        print(f"  Disagreements : {len(bad)}")
        for key, x, y in bad:
            system = coder_a[key].get("System", "")
            print(f"    {key:<32} {system:<18} A={x:<4} B={y}")
            disagreements.append({"dimension": field, "CitationKey": key, "System": system,
                                  "coder_A": x, "coder_B": y, "adjudicated_label": "", "note": ""})
        results.append({"dimension": field, "n": n, "agree_n": agree_n,
                        "raw_agreement_pct": round(100 * p_o, 1),
                        "kappa": "" if kappa is None else round(kappa, 3),
                        "ci95_low": "" if not ci else round(ci[0], 3),
                        "ci95_high": "" if not ci else round(ci[1], 3),
                        "band_point": band, "band_ci_lower": band_lo,
                        "gwet_ac1": "" if ac1 is None else round(ac1, 3),
                        "n_disagreements": len(bad), "boot": args.boot, "seed": args.seed})

        # check 3: per-category agreement
        print("  Per-category agreement (A uses / B uses / both / positive agreement):")
        for c in sorted(set(a) | set(b), key=lambda s: (len(s), s)):
            na, nb = a.count(c), b.count(c)
            both = sum(1 for x, y in zip(a, b) if x == c and y == c)
            pos = 2.0 * both / (na + nb) if (na + nb) else None
            flag = "  <- rare (<3 uses)" if max(na, nb) < 3 else ""
            print(f"    {c:<5} {na:>3} / {nb:>3} / {both:>3} / "
                  f"{'n/a' if pos is None else f'{pos:.2f}'}{flag}")
            cat_rows.append({"dimension": field, "label": c, "coder_A_uses": na,
                             "coder_B_uses": nb, "both": both,
                             "positive_agreement": "" if pos is None else round(pos, 3)})

    ks = [r["kappa"] for r in results if r["kappa"] != ""]
    if len(ks) > 1:
        print(f"\n  Mean of the {len(ks)} kappas = {sum(ks) / len(ks):.3f} "
              "(unweighted mean across different dimensions; descriptive only).")

    # --- check 4: contingency for a pair of labels ---
    cont_rows = []
    if "D3_navigation" in labels and "P_pipeline" in labels:
        try:
            d3_label, p_label = [s.strip() for s in args.pair.split(",")]
        except ValueError:
            sys.exit("ERROR: --pair must look like N4,P3")
        d3a, d3b = labels["D3_navigation"]
        pa, pb = labels["P_pipeline"]
        print(f"\n  Check 4 - Co-occurrence of {d3_label} (D3) and {p_label} (P) in the double-coded sample")
        print("  This describes the association between two labels; it is not a test of")
        print("  independence between the two dimensions.")
        views = [("Coder A (D3 and P by A)", d3a, pa),
                 ("Coder B (D3 and P by B)", d3b, pb),
                 ("Cross: D3 by A, P by B", d3a, pb)]
        for name, d3x, px in views:
            c = Counter((x == d3_label, y == p_label) for x, y in zip(d3x, px))
            print(f"    {name:<26} {d3_label}&{p_label}={c[(True, True)]:>2}  "
                  f"{d3_label} only={c[(True, False)]:>2}  {p_label} only={c[(False, True)]:>2}  "
                  f"neither={c[(False, False)]:>2}")
            cont_rows.append({"view": name, "both": c[(True, True)],
                              "d3_only": c[(True, False)], "p_only": c[(False, True)],
                              "neither": c[(False, False)]})
        dissoc = [k for k, x, y in zip(keys, d3a, pa) if (x == d3_label) != (y == p_label)]
        if dissoc:
            print(f"    Studies where Coder A gave one label but not the other: {', '.join(dissoc)}")
        if corpus:
            Nn = len(corpus)
            d3_all = sum(1 for r in corpus.values() if r["D3"].strip() == d3_label)
            p_all = sum(1 for r in corpus.values() if r["P"].strip() == p_label)
            both_all = sum(1 for r in corpus.values()
                           if r["D3"].strip() == d3_label and r["P"].strip() == p_label)
            print(f"    Whole corpus ({Nn} studies): {d3_label}={d3_all}, {p_label}={p_all}, "
                  f"both={both_all}, {d3_label} without {p_label}={d3_all - both_all}, "
                  f"{p_label} without {d3_label}={p_all - both_all}")
            cont_rows.append({"view": "Whole corpus (table)", "both": both_all,
                              "d3_only": d3_all - both_all, "p_only": p_all - both_all,
                              "neither": Nn - d3_all - p_all + both_all})

    # --- check 5: sample vs corpus ---
    samp_rows = []
    if corpus:
        Nn = len(corpus)
        print(f"\n  Check 5 - Sample vs corpus ({n} of {Nn}); expected count if a simple random draw")
        print("  (hypergeometric upper-tail p; uncorrected for multiple labels; the script")
        print("  cannot show how the sample was drawn, only how it compares with the corpus)")
        for field, tcol, label, _ in dims:
            a, _ = labels[field]
            corp_counts = Counter((r[tcol] or "").strip() for r in corpus.values())
            samp_counts = Counter(a)
            print(f"    {label}")
            for c in sorted(corp_counts, key=lambda s: (len(s), s)):
                K, k = corp_counts[c], samp_counts.get(c, 0)
                exp = n * K / Nn
                p_hi = hypergeom_upper(Nn, K, n, k)
                p_lo = hypergeom_lower(Nn, K, n, k)
                flag = ""
                if p_hi < 0.05:
                    flag = "  <- over-represented"
                elif p_lo < 0.05:
                    flag = "  <- under-represented"
                if K >= 5 or flag:
                    print(f"      {c:<5} corpus={K:>3}  sample={k:>2}  expected={exp:>5.1f}  "
                          f"P(X>={k})={p_hi:.3f}{flag}")
                samp_rows.append({"dimension": field, "label": c, "corpus_n": K,
                                  "sample_n": k, "expected_if_random": round(exp, 2),
                                  "p_upper": round(p_hi, 4), "p_lower": round(p_lo, 4)})

    # --- outputs ---
    os.makedirs(args.out_dir, exist_ok=True)
    write_csv(os.path.join(args.out_dir, "kappa_results.csv"), list(results[0]), results)
    write_csv(os.path.join(args.out_dir, "kappa_disagreements.csv"),
              ["dimension", "CitationKey", "System", "coder_A", "coder_B",
               "adjudicated_label", "note"], disagreements)
    write_csv(os.path.join(args.out_dir, "kappa_category_agreement.csv"),
              ["dimension", "label", "coder_A_uses", "coder_B_uses", "both", "positive_agreement"],
              cat_rows)
    written = ["kappa_results.csv", "kappa_disagreements.csv", "kappa_category_agreement.csv"]
    if cont_rows:
        write_csv(os.path.join(args.out_dir, "label_pair_contingency.csv"),
                  ["view", "both", "d3_only", "p_only", "neither"], cont_rows)
        written.append("label_pair_contingency.csv")
    if samp_rows:
        write_csv(os.path.join(args.out_dir, "sample_vs_corpus.csv"),
                  ["dimension", "label", "corpus_n", "sample_n", "expected_if_random",
                   "p_upper", "p_lower"], samp_rows)
        written.append("sample_vs_corpus.csv")

    print("\n" + sep)
    print("  SUMMARY (agreement BEFORE adjudication)")
    print("  " + "-" * 68)
    for r in results:
        k = f"{r['kappa']:.3f}" if r["kappa"] != "" else "undefined"
        lo = f"{r['ci95_low']:.3f}" if r["ci95_low"] != "" else "n/a"
        print(f"  {r['dimension']:<15} kappa = {k}  (CI low {lo}, {r['band_ci_lower']})  "
              f"raw = {r['raw_agreement_pct']}%  disagreements = {r['n_disagreements']}")
    print(sep)
    for w in written:
        print(f"  Written: {os.path.join(args.out_dir, w)}")
    print("  Fill `adjudicated_label` and `note` in kappa_disagreements.csv after discussion,")
    print("  and report the pre-adjudication agreement.")
    print()


if __name__ == "__main__":
    main()
