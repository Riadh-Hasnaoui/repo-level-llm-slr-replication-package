"""Full-design-space extension of the association-rule mining.


This script keeps the ORIGINAL mining configuration of mine_rules.py -- one
label per dimension, FP-Growth, minimum support 5 studies (3.8 %), confidence
>= 70 %, lift > 1.20, one-label antecedent and consequent -- and adds the four
substrate/indexing/integration dimensions (d1, d2, d4) and the three memory
lenses (g, tc, m) to the transaction, so that the cross-dimensional structure is
computed over the whole design space rather than over task/navigation/pipeline
only. Task and navigation FAMILIES are deliberately excluded (they are derived
from their categories, so including both levels would create rules that hold by
construction -- the level-separation rule of mine_rules.py is preserved).

Input : studies.csv (130 studies; one label per dimension, incl. d1,d2,d4,g,tc,m)
Output: Association_mine_rules_full_design_space.csv
        Association_mine_counts_full_design_space.csv
"""
import csv
import pandas as pd
from mlxtend.preprocessing import TransactionEncoder
from mlxtend.frequent_patterns import fpgrowth, association_rules

INPUT_CSV = "studies.csv"
OUTPUT_CSV = "Association_mine_rules_full_design_space.csv"
COUNTS_CSV = "Association_mine_counts_full_design_space.csv"
CORPUS_SIZE = 130
MIN_COUNT = 5
MIN_CONFIDENCE = 0.70
MIN_LIFT = 1.20

DIMS = ["task_category", "nav_category", "pipeline_class", "d1_substrate", "d2_indexing", "d4_integration", "g_granularity", "tc_temporal", "m_memory"]


def load(path):
    studies = [r for r in csv.DictReader(open(path, newline="", encoding="utf-8"))
               if r["system_id"].strip()]
    if len(studies) != CORPUS_SIZE:
        raise ValueError(f"Expected {CORPUS_SIZE} studies, found {len(studies)}")
    return studies


def main():
    studies = load(INPUT_CSV)
    txs = [[s[d].strip() for d in DIMS] for s in studies]
    enc = TransactionEncoder()
    X = pd.DataFrame(enc.fit(txs).transform(txs), columns=enc.columns_)
    freq = fpgrowth(X, min_support=MIN_COUNT / CORPUS_SIZE, use_colnames=True)
    rules = association_rules(freq, metric="confidence", min_threshold=MIN_CONFIDENCE)
    rules = rules[rules["lift"] > MIN_LIFT]
    one = lambda fs: len(fs) == 1
    r11 = rules[rules["antecedents"].apply(one) & rules["consequents"].apply(one)].copy()
    r11["antecedent"] = r11["antecedents"].apply(lambda fs: list(fs)[0])
    r11["consequent"] = r11["consequents"].apply(lambda fs: list(fs)[0])
    r11["support_n"] = (r11["support"] * CORPUS_SIZE).round().astype(int)
    r11["support_pct"] = (r11["support"] * 100).round(1)
    r11["confidence_pct"] = (r11["confidence"] * 100).round(1)
    r11 = r11.sort_values("lift", ascending=False)
    out = r11[["antecedent", "consequent", "support_n", "support_pct", "confidence_pct", "lift"]]
    out.to_csv(OUTPUT_CSV, index=False)

    # count rules whose antecedent or consequent uses a newly added dimension
    newdim = {f"L{i}" for i in range(1, 15)} | {f"O{i}" for i in range(1, 17)} | \
             {f"I{i}" for i in range(1, 14)} | {"G1", "G2", "G3"} | \
             {"TC0", "TC1", "TC2", "TC3"} | {"M0", "M1", "M2", "M3"}
    n_new = int(out.apply(lambda r: (r.antecedent in newdim) or (r.consequent in newdim), axis=1).sum())

    with open(COUNTS_CSV, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["level", "n_studies", "n_frequent_itemsets", "n_rules_conf_and_lift",
                    "n_rules_1_to_1", "n_rules_1_to_1_involving_new_dims"])
        w.writerow(["full_design_space", CORPUS_SIZE, len(freq), len(rules), len(out), n_new])

    print(f"frequent itemsets: {len(freq)}")
    print(f"1-to-1 rules (conf>={MIN_CONFIDENCE:.0%}, lift>{MIN_LIFT}): {len(out)}")
    print(f"  of which involve D1/D2/D4/G/TC/M: {n_new}")
    print(out.head(12).to_string(index=False))


if __name__ == "__main__":
    main()
