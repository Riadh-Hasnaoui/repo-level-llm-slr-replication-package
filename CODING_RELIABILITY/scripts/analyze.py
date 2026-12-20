#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
analyze.py -- agreement between Coder A (published table) and Coder B on the contested population.

Coder B labelled P alone first (pass 1), then D3 alone (pass 2), so P is blind to D3.

    python scripts/analyze.py --table TABLE.csv --key KEY.csv --pass1 P_FILLED.csv --pass2 D3_FILLED.csv
    python scripts/analyze.py --selftest

Reports, before adjudication: raw agreement, Cohen's kappa with a bootstrap 95% CI, Gwet's AC1,
Landis-Koch band, for the 37 contested studies, the 35 family studies, the 35 P3 studies and the controls.
Answers the reviewer: (1) how many of the 35 family studies Coder B labels P3 when coding P alone;
(2) how many controls (studies outside both lists) Coder B labels P3 (false positives);
(3) the N4 -> P3 rule recomputed from Coder B's independent labels, and, when the whole corpus was
coded, the P3 rule for every D3 label of the table.
Refuses to run on blank or invalid cells. Reads comma, semicolon or tab separated files (Excel in a
French locale saves with semicolons). Never modifies an input file. Standard library only.
"""
import argparse
import csv
import os
import random
import re
import sys
from collections import Counter

FAMILY = {"N4", "N14", "N16"}
VALID = {"D3": re.compile(r"^N(?:[1-9]|1[0-8])$"), "P": re.compile(r"^P[1-5]$")}


# ---------------------------------------------------------------- statistics
def landis_koch_band(k):
    if k is None:
        return "n/a"
    for limit, name in ((0.0, "poor (below chance)"), (0.21, "slight"), (0.41, "fair"),
                        (0.61, "moderate"), (0.81, "substantial")):
        if k < limit:
            return name
    return "almost perfect"


def cohen_kappa(a, b):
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
    n = len(a)
    cats = sorted(set(a) | set(b))
    if n == 0 or len(cats) < 2:
        return None
    p_o = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    p_e = sum(((ca[c] + cb[c]) / (2.0 * n)) * (1 - (ca[c] + cb[c]) / (2.0 * n)) for c in cats) / (len(cats) - 1)
    return None if abs(1.0 - p_e) < 1e-12 else (p_o - p_e) / (1.0 - p_e)


def bootstrap_ci(a, b, n_boot, seed):
    rng = random.Random(seed)
    n = len(a)
    vals = []
    for _ in range(n_boot):
        idx = [rng.randrange(n) for _ in range(n)]
        _, k = cohen_kappa([a[i] for i in idx], [b[i] for i in idx])
        if k is not None:
            vals.append(k)
    if len(vals) < max(10, n_boot // 2):
        return None
    vals.sort()
    return vals[int(0.025 * (len(vals) - 1))], vals[int(round(0.975 * (len(vals) - 1)))]


def selftest():
    a = ["y"] * 25 + ["n"] * 25
    b = ["y"] * 20 + ["n"] * 5 + ["y"] * 10 + ["n"] * 15
    p_o, k = cohen_kappa(["y"] * 20 + ["y"] * 5 + ["n"] * 10 + ["n"] * 15, b)
    assert abs(p_o - 0.70) < 1e-9 and abs(k - 0.40) < 1e-9
    assert cohen_kappa(list("abcabc"), list("abcabc"))[1] == 1.0
    assert cohen_kappa(["x"] * 5, ["x"] * 5)[1] is None
    x = ["y"] * 25 + ["n"] * 25
    assert abs(gwet_ac1(x, b) - 0.205 / 0.505) < 1e-9
    ci = bootstrap_ci(x, b, 2000, 1)
    assert ci and bootstrap_ci(x, b, 2000, 1) == ci
    print("Self-test passed: kappa = 0.400, perfect = 1.000, undefined case, Gwet AC1, "
          "bootstrap reproducible.")


# ---------------------------------------------------------------------- io
def read_sheet(path):
    with open(path, newline="", encoding="utf-8-sig") as h:
        first = h.readline()
        delim = max([",", ";", "\t"], key=first.count)
        h.seek(0)
        rows = list(csv.DictReader(h, delimiter=delim))
    out = {}
    for r in rows:
        r = {(k or "").strip(): (v or "").strip() for k, v in r.items()}
        key = r.get("CitationKey", "")
        if key:
            if key in out:
                sys.exit(f"ERROR: duplicate CitationKey {key} in {path}")
            out[key] = r
    if not out:
        sys.exit(f"ERROR: no row with a CitationKey in {path}")
    return out


def write(path, fields, rows):
    with open(path, "w", newline="", encoding="utf-8") as h:
        w = csv.DictWriter(h, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)


def fmt(x):
    return "undefined" if x is None else f"{x:.3f}"


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--table")
    ap.add_argument("--key")
    ap.add_argument("--pass1")
    ap.add_argument("--pass2")
    ap.add_argument("--boot", type=int, default=5000)
    ap.add_argument("--seed", type=int, default=20260101)
    ap.add_argument("--out-dir", default="results")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if not all([a.table, a.key, a.pass1, a.pass2]):
        ap.print_help()
        sys.exit(1)

    table, key, p1, p2 = read_sheet(a.table), read_sheet(a.key), read_sheet(a.pass1), read_sheet(a.pass2)
    if not (set(key) == set(p1) == set(p2)):
        sys.exit("ERROR: the key and the two coder sheets do not cover the same studies.\n"
                 f"  key only: {sorted(set(key) - set(p1))[:5]}  pass1 only: {sorted(set(p1) - set(key))[:5]}  "
                 f"pass2 only: {sorted(set(p2) - set(key))[:5]}")
    missing = [k for k in key if k not in table]
    if missing:
        sys.exit(f"ERROR: studies missing from the classification table: {missing}")

    problems = []
    B = {}
    for k in key:
        pv = p1[k].get("P_pipeline", "").upper()
        dv = p2[k].get("D3_navigation", "").upper()
        if not pv:
            problems.append(f"pass 1: blank P_pipeline for {k}")
        elif not VALID["P"].match(pv):
            problems.append(f"pass 1: invalid P_pipeline '{pv}' for {k}")
        if not dv:
            problems.append(f"pass 2: blank D3_navigation for {k}")
        elif not VALID["D3"].match(dv):
            problems.append(f"pass 2: invalid D3_navigation '{dv}' for {k}")
        B[k] = {"P": pv, "D3": dv}
    if problems:
        print("ERROR: sheets not ready; nothing computed.")
        for p in problems[:40]:
            print("  -", p)
        sys.exit(1)

    A = {k: {"D3": table[k]["D3"].upper(), "P": table[k]["P"].upper()} for k in key}
    for k in key:
        if key[k].get("A_D3", "").upper() != A[k]["D3"] or key[k].get("A_P", "").upper() != A[k]["P"]:
            print(f"[WARNING] key and table disagree on Coder A's labels for {k}")
    group = {k: key[k]["group"] for k in key}
    CONTESTED_GROUPS = {"family+P3", "family only", "P3 only"}
    contested = sorted(k for k in key if group[k] in CONTESTED_GROUPS)
    controls = sorted(k for k in key if group[k] not in CONTESTED_GROUPS)
    boundary = sorted(k for k in key if group[k] == "control-boundary")
    other = sorted(k for k in key if group[k] == "control-other")
    fam_all = {k for k, r in table.items() if r["D3"].upper() in FAMILY}
    p3_all = {k for k, r in table.items() if r["P"].upper() == "P3"}
    family = sorted(k for k in contested if A[k]["D3"] in FAMILY)
    p3 = sorted(k for k in contested if A[k]["P"] == "P3")
    name = lambda k: table[k]["System"]  # noqa: E731

    sep = "=" * 74
    print(f"\n{sep}\n  Coder A (table) vs Coder B (P alone first, then D3 alone)\n{sep}")
    print(f"  Corpus: family {len(fam_all)}, P3 {len(p3_all)}, overlap {len(fam_all & p3_all)}, "
          f"union {len(fam_all | p3_all)}")
    print(f"  Coded by Coder B: {len(key)} studies = contested {len(contested)} + controls {len(controls)}"
          f" (boundary {len(boundary)}, other {len(other)})" + ("  [whole corpus]" if len(key) == len(table) else ""))
    if set(contested) != (fam_all | p3_all):
        print("  [WARNING] the contested studies in the key differ from family UNION P3 in the table.")

    subsets = [("contested (37)", contested), ("family (A: N4/N14/N16)", family), ("P3 (A)", p3),
               ("controls (outside both lists)", controls), ("controls P2/P4/P5", boundary),
               ("controls P1", other), ("all coded", sorted(key))]
    rows, values = [], []
    print("\n  Agreement before adjudication")
    for label, ks in subsets:
        if len(ks) < 5:
            continue
        for dim in ("D3", "P"):
            x, y = [A[k][dim] for k in ks], [B[k][dim] for k in ks]
            p_o, kap = cohen_kappa(x, y)
            ci = bootstrap_ci(x, y, a.boot, a.seed) if kap is not None else None
            ac1 = gwet_ac1(x, y)
            ag = sum(i == j for i, j in zip(x, y))
            ci_t = f"[{ci[0]:.3f}, {ci[1]:.3f}]" if ci else "n/a"
            print(f"  {label:<24} {dim:<3} n={len(ks):>2} agree={ag}/{len(ks)} ({100 * p_o:.1f}%) "
                  f"kappa={fmt(kap)} {ci_t} AC1={fmt(ac1)} [{landis_koch_band(kap)}]")
            rows.append({"subset": label, "dimension": dim, "n": len(ks), "agree_n": ag,
                         "raw_agreement_pct": round(100 * p_o, 1),
                         "kappa": "" if kap is None else round(kap, 3),
                         "ci95_low": "" if not ci else round(ci[0], 3),
                         "ci95_high": "" if not ci else round(ci[1], 3),
                         "gwet_ac1": "" if ac1 is None else round(ac1, 3),
                         "band_point": landis_koch_band(kap)})
            if label.startswith("contested"):
                values += [f"K_{dim} = {fmt(kap)}", f"CI_{dim} = {ci_t}",
                           f"RAW_{dim} = {100 * p_o:.1f}% ({ag}/{len(ks)})", f"AC1_{dim} = {fmt(ac1)}"]
            if label.startswith("controls (outside"):
                values += [f"CONTROL_RAW_{dim} = {100 * p_o:.1f}% ({ag}/{len(ks)})"]
    print("  Note: if almost all studies share one label, kappa can be low while raw agreement is high;")
    print("  report raw agreement and AC1 with kappa.")

    blind_p3 = [k for k in family if B[k]["P"] == "P3"]
    not_p3 = [k for k in family if B[k]["P"] != "P3"]
    p3_family_d3 = [k for k in p3 if B[k]["D3"] in FAMILY]
    print("\n  Reviewer's question: is P3 read off the navigation label?")
    print(f"  Family studies (Coder A: N4/N14/N16): {len(family)}")
    print(f"    Coder B labelled P3, coding P alone before D3 : {len(blind_p3)} of {len(family)}")
    if not_p3:
        print("    not P3 for Coder B: " + ", ".join(
            f"{name(k)} (A:{A[k]['P']} B:{B[k]['P']})" for k in not_p3))
    print(f"  P3 studies (Coder A): {len(p3)}; Coder B's D3 is in the family for {len(p3_family_d3)}")
    c = Counter((A[k]["D3"] in FAMILY, B[k]["P"] == "P3") for k in contested)
    print(f"  Contested: family (A) x P3 (B, blind to D3): family&P3={c[(True, True)]}  "
          f"family only={c[(True, False)]}  P3 only={c[(False, True)]}  neither={c[(False, False)]}")
    diverge = [k for k in contested if (A[k]["D3"] in FAMILY) != (A[k]["P"] == "P3")]
    print("  Studies where Coder A's family and P3 labels differ: " + ", ".join(
        f"{name(k)} (A: {A[k]['D3']}/{A[k]['P']}; B: {B[k]['D3']}/{B[k]['P']})" for k in diverge))
    print("  This shows the labels are reproducible without D3 in view; it does not show that the")
    print("  two constructs are independent (P3 is defined through the same agentic choice).")
    values += [f"N_FAMILY = {len(family)}", f"N_BLIND_P3 = {len(blind_p3)}",
               f"N_CONTESTED = {len(contested)}",
               "FAMILY_NOT_P3_BY_B = " + ("; ".join(f"{name(k)} (A:{A[k]['P']} B:{B[k]['P']})"
                                                  for k in not_p3) or "none"),
               "DIVERGENT_BY_A = " + "; ".join(f"{name(k)} (A {A[k]['D3']}/{A[k]['P']}, B {B[k]['D3']}/{B[k]['P']})"
                                               for k in diverge)]


    # ---- (2) false positives on controls, (3) rule replication
    def wilson_upper(x, n, z=1.96):
        if n == 0:
            return None
        ph = x / n
        den = 1 + z * z / n
        centre = ph + z * z / (2 * n)
        half = z * ((ph * (1 - ph) / n + z * z / (4 * n * n)) ** 0.5)
        return (centre + half) / den

    if controls:
        fp = [k for k in controls if B[k]["P"] == "P3"]
        up = wilson_upper(len(fp), len(controls))
        print(f"\n  Controls (outside both lists; Coder A: not family and not P3): {len(controls)}")
        print(f"    Coder B labelled P3 (false positives): {len(fp)} of {len(controls)}"
              f"  (Wilson 95% upper bound {100 * up:.1f}%)")
        for lab, grp in (("P2/P4/P5 controls", boundary), ("P1 controls", other)):
            if grp:
                g = [k for k in grp if B[k]["P"] == "P3"]
                print(f"      {lab}: {len(g)} of {len(grp)}")
        if fp:
            print("    " + ", ".join(f"{name(k)} (A:{A[k]['P']} B:{B[k]['P']})" for k in fp))
        values += [f"N_CONTROLS = {len(controls)}", f"N_FP = {len(fp)}",
                   f"FP_UPPER95 = {100 * up:.1f}%",
                   "FP_STUDIES = " + ("; ".join(f"{name(k)} (A:{A[k]['P']} B:{B[k]['P']})" for k in fp) or "none")]

    coded = sorted(key)
    rule_rows = []
    d3_labels = sorted({A[k]["D3"] for k in coded}, key=lambda x: int(x[1:]))
    print("\n  Rule 'D3 -> P3' recomputed with Coder B's independent labels (P coded before D3)")
    print("  D3 code  n(A)  P3 by A   P3 by B | A's D3   P3 by B | B's D3")
    for d in d3_labels:
        ia = [k for k in coded if A[k]["D3"] == d]
        ib = [k for k in coded if B[k]["D3"] == d]
        pa = sum(A[k]["P"] == "P3" for k in ia)
        pb = sum(B[k]["P"] == "P3" for k in ia)
        pbb = sum(B[k]["P"] == "P3" for k in ib)
        if pa or pb or pbb:
            print(f"  {d:<7} {len(ia):>4}  {pa:>3}/{len(ia):<3} {100 * pa / len(ia):>4.0f}%   "
                  f"{pb:>3}/{len(ia):<3} {100 * pb / len(ia):>4.0f}%      {pbb:>3}/{len(ib) or 0:<3}"
                  f"{(' %4.0f%%' % (100 * pbb / len(ib))) if ib else '   n/a'}")
        rule_rows.append({"D3_label": d, "n_by_A": len(ia), "P3_by_A": pa,
                          "conf_A": round(pa / len(ia), 3) if ia else "",
                          "P3_by_B_given_A_D3": pb, "conf_B_given_A_D3": round(pb / len(ia), 3) if ia else "",
                          "n_by_B": len(ib), "P3_by_B_given_B_D3": pbb,
                          "conf_B_given_B_D3": round(pbb / len(ib), 3) if ib else ""})
    n4 = [r for r in rule_rows if r["D3_label"] == "N4"]
    if n4:
        r = n4[0]
        print(f"  N4 -> P3: confidence {r['P3_by_A']}/{r['n_by_A']} for Coder A; "
              f"{r['P3_by_B_given_A_D3']}/{r['n_by_A']} with Coder B's blind P (A's D3).")
        values += [f"N4_CONF_A = {r['P3_by_A']}/{r['n_by_A']}",
                   f"N4_CONF_B = {r['P3_by_B_given_A_D3']}/{r['n_by_A']}"]
    if len(key) < len(table):
        print("  Note: the corpus was not coded entirely, so rules other than those whose antecedent is")
        print("  fully inside the coded set are incomplete; use the whole corpus for a full replication.")

    dis = [{"dimension": d, "CitationKey": k, "System": name(k), "group": group[k],
            "coder_A": A[k][d], "coder_B": B[k][d], "adjudicated_label": "", "note": ""}
           for d in ("D3", "P") for k in sorted(key) if A[k][d] != B[k][d]]
    n_dis = {d: sum(1 for r in dis if r["dimension"] == d and r["group"] in CONTESTED_GROUPS) for d in ("D3", "P")}
    values += [f"N_DIS_D3 = {n_dis['D3']}", f"N_DIS_P = {n_dis['P']}"]
    per = [{"CitationKey": k, "System": name(k), "group": group[k],
            "A_D3": A[k]["D3"], "B_D3": B[k]["D3"], "D3_agree": A[k]["D3"] == B[k]["D3"],
            "A_P": A[k]["P"], "B_P": B[k]["P"], "P_agree": A[k]["P"] == B[k]["P"]}
           for k in sorted(key, key=lambda s: name(s).lower())]

    os.makedirs(a.out_dir, exist_ok=True)
    write(os.path.join(a.out_dir, "agreement_by_subset.csv"),
          ["subset", "dimension", "n", "agree_n", "raw_agreement_pct", "kappa", "ci95_low", "ci95_high",
           "gwet_ac1", "band_point"], rows)
    write(os.path.join(a.out_dir, "disagreements.csv"),
          ["dimension", "CitationKey", "System", "group", "coder_A", "coder_B", "adjudicated_label", "note"], dis)
    write(os.path.join(a.out_dir, "per_study_comparison.csv"), list(per[0]), per)
    write(os.path.join(a.out_dir, "rule_replication.csv"), list(rule_rows[0]), rule_rows)
    with open(os.path.join(a.out_dir, "values_for_reply.txt"), "w", encoding="utf-8") as h:
        h.write("Values for the placeholders of 05_reviewer_response/ (pre-adjudication)\n")
        h.write("\n".join(values) + "\n")
    print(f"\n  Written to {a.out_dir}/: agreement_by_subset.csv, disagreements.csv, "
          "per_study_comparison.csv, rule_replication.csv, values_for_reply.txt")
    print("  Fill `adjudicated_label` and `note` after discussion; report pre-adjudication values.\n")


if __name__ == "__main__":
    main()
