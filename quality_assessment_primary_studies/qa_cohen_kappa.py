#!/usr/bin/env python3
"""Cohen's kappa — full 18-item QA checklist + E1-E4 concern bands.

Items (section 3.2): A1 A2 A3 B1 B2 B3 B4 C1 C2 C3 D1 D2 E1 E2 E3 E4 F1 F2
Scale: Y / P / N (categorical labels).

Algorithm
---------
Input: two pre-discussion rater CSVs (CitationKey + 18 item columns).

1. Align rows on CitationKey (N = 130).
2. For each of the 18 items:
   - 3x3 contingency over {Y,P,N}
   - P_o = trace/N ; P_e = sum_k (r1_k/N)(r2_k/N)
   - kappa = (P_o - P_e)/(1 - P_e)
3. mean_kappa_18 = arithmetic mean of the 18 item kappas.
4. Band-level kappa (concern flag):
   - E_block_pct = (Y + 0.5*P) over E1..E4 / 4 * 100
   - band: >=80 | 60-79 | <60
   - same kappa formula on the 3x3 band contingency (PRIMARY).
5. Landis & Koch (1977) label for each kappa.
6. Outputs:
   - <prefix>_item_kappas.csv
   - <prefix>_band_kappa.csv
   - <prefix>_confusion_matrix.csv
   - <prefix>_result.csv

Usage:
  python3 qa_cohen_kappa.py rater1.csv rater2.csv out_prefix
"""
from __future__ import annotations
import csv, sys
from collections import OrderedDict

ITEMS = ["A1","A2","A3","B1","B2","B3","B4","C1","C2","C3","D1","D2",
         "E1","E2","E3","E4","F1","F2"]
YN = ["Y","P","N"]
BANDS = ["\u226580", "60-79", "<60"]
E_ITEMS = ["E1","E2","E3","E4"]


def load(path):
    out = OrderedDict()
    with open(path, newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            out[row["CitationKey"]] = row
    return out


def kappa_from_matrix(M, levels):
    n = len(levels)
    N = sum(sum(r) for r in M)
    if N == 0:
        raise ValueError("empty matrix")
    trace = sum(M[i][i] for i in range(n))
    Po = trace / N
    r1 = [sum(M[i][j] for j in range(n)) for i in range(n)]
    r2 = [sum(M[i][j] for i in range(n)) for j in range(n)]
    Pe = sum((r1[k] / N) * (r2[k] / N) for k in range(n))
    if abs(1 - Pe) < 1e-12:
        kappa = 1.0 if abs(Po - 1) < 1e-12 else float("nan")
    else:
        kappa = (Po - Pe) / (1 - Pe)
    return Po, Pe, kappa, N, r1, r2


def label_matrix(r1, r2, key, levels, keys):
    idx = {lv: i for i, lv in enumerate(levels)}
    n = len(levels)
    M = [[0]*n for _ in range(n)]
    for k in keys:
        M[idx[r1[k][key]]][idx[r2[k][key]]] += 1
    return M


def landis_koch(kappa):
    if kappa != kappa:
        return "undefined"
    if kappa < 0: return "poor"
    if kappa <= 0.20: return "slight"
    if kappa <= 0.40: return "fair"
    if kappa <= 0.60: return "moderate"
    if kappa <= 0.80: return "substantial"
    return "almost perfect"


def e_band(row):
    s = 0.0
    for it in E_ITEMS:
        v = row[it]
        s += 1.0 if v == "Y" else (0.5 if v == "P" else 0.0)
    pct = s / 4.0 * 100.0
    if pct >= 80: return BANDS[0]
    if pct >= 60: return BANDS[1]
    return BANDS[2]


def main(argv):
    if len(argv) != 4:
        print(__doc__); return 2
    p1, p2, out = argv[1], argv[2], argv[3]
    r1, r2 = load(p1), load(p2)
    keys = sorted(set(r1) & set(r2))
    print(f"N = {len(keys)} studies aligned on CitationKey")

    # Item-level kappa x18
    item_rows = []
    kappas = []
    for it in ITEMS:
        M = label_matrix(r1, r2, it, YN, keys)
        Po, Pe, kap, N, _, _ = kappa_from_matrix(M, YN)
        item_rows.append((it, N, Po, Pe, kap, landis_koch(kap)))
        kappas.append(kap)
    mean_k = sum(kappas) / len(kappas)

    with open(out + "_item_kappas.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["item","N","P_o","P_e","kappa","kappa_2dp","landis_koch_1977"])
        for it,N,Po,Pe,kap,lab in item_rows:
            w.writerow([it,N,f"{Po:.6f}",f"{Pe:.6f}",f"{kap:.6f}",f"{kap:.2f}",lab])
        w.writerow(["mean_kappa_18_items", len(keys), "", "",
                    f"{mean_k:.6f}", f"{mean_k:.2f}", landis_koch(mean_k)])

    # Band kappa
    b1 = {k: {"Band": e_band(r1[k])} for k in keys}
    b2 = {k: {"Band": e_band(r2[k])} for k in keys}
    Mb = label_matrix(b1, b2, "Band", BANDS, keys)
    Po_b, Pe_b, kap_b, Nb, m1, m2 = kappa_from_matrix(Mb, BANDS)

    with open(out + "_confusion_matrix.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["r1\\r2"] + BANDS + ["r1_total"])
        for i, lv in enumerate(BANDS):
            w.writerow([lv] + Mb[i] + [m1[i]])
        w.writerow(["r2_total"] + m2 + [sum(m2)])

    with open(out + "_band_kappa.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["metric","value"])
        w.writerow(["N_studies", Nb])
        w.writerow(["P_o", f"{Po_b:.6f}"])
        w.writerow(["P_e", f"{Pe_b:.6f}"])
        w.writerow(["cohen_kappa_bands_E1_E4", f"{kap_b:.6f}"])
        w.writerow(["kappa_2dp", f"{kap_b:.2f}"])
        w.writerow(["landis_koch_1977", landis_koch(kap_b)])

    with open(out + "_result.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["metric","value"])
        w.writerow(["N_studies", len(keys)])
        w.writerow(["n_items", 18])
        w.writerow(["mean_kappa_18_items", f"{mean_k:.6f}"])
        w.writerow(["mean_kappa_18_items_2dp", f"{mean_k:.2f}"])
        w.writerow(["band_kappa_E1_E4", f"{kap_b:.6f}"])
        w.writerow(["band_kappa_E1_E4_2dp", f"{kap_b:.2f}"])
        w.writerow(["landis_koch_bands", landis_koch(kap_b)])
        w.writerow(["landis_koch_mean_18", landis_koch(mean_k)])

    print("Item-level kappa (18 items, Y/P/N):")
    for it,N,Po,Pe,kap,lab in item_rows:
        print(f"  {it}: k={kap:.4f} ({kap:.2f}) [{lab}] Po={Po:.4f} Pe={Pe:.4f}")
    print(f"  mean kappa(18) = {mean_k:.4f} ({mean_k:.2f}) [{landis_koch(mean_k)}]")
    print("Band-level kappa (E1-E4):")
    for i, lv in enumerate(BANDS):
        print(f"  {lv}: " + " ".join(str(Mb[i][j]) for j in range(3)))
    print(f"P_o={Po_b:.6f} P_e={Pe_b:.6f} kappa={kap_b:.6f} ({kap_b:.2f}) [{landis_koch(kap_b)}]")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
