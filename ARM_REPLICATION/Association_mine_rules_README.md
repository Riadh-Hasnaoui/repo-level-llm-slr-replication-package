# Association Rule Mining

This folder contains a public replication script for association rule mining over the classified software-engineering study corpus.

## Files

- `mine_rules.py`: ARM implementation using FP-Growth. It also contains the task-family and navigation-family mappings.
- `studies.csv`: input corpus containing one row per primary study.
- `Association_mine_rules_output.csv`: generated association-rule results, with a `level` column (`category` or `family`).
- `Association_mine_counts.csv`: generated counts of frequent itemsets and rules after each filtering step, for each level.
- `Association_run_info.txt`: generated run log with the Python, pandas, and mlxtend versions, the SHA-256 hash of `studies.csv`, and the thresholds used.
- `requirements.txt`: Python dependencies.

## Method

The script applies FP-Growth using `mlxtend` and generates association rules from one transaction per study, with one label per dimension.

Task and navigation families are derived from their categories. Placing a category and its parent family in the same transaction would produce rules that hold by construction. The script therefore mines two levels separately:

| Level | Items in each transaction |
|---|---|
| `category` | Task category (for example `T1`), navigation category (for example `N4`), pipeline class (for example `P3`) |
| `family` | Derived task family (for example `TF_GenerationCentric`), derived navigation family (for example `NF_AgenticSearchPolicyExploration`), pipeline class (for example `P3`) |

The task-family and navigation-family mappings are defined in `mine_rules.py` and correspond to the family tables of the paper.

Rules are filtered in this order: confidence, lift, single-label consequent, single-label antecedent. Only rules with one item in the antecedent and one item in the consequent are written to the output. This keeps the results suitable for reporting and interpretation.

## Thresholds

| Parameter | Value | Meaning |
|---|---:|---|
| Corpus size | 130 | Number of primary studies |
| Minimum support | 5/130 = 0.03846 | At least five studies |
| Minimum confidence | 0.70 | At least 70% confidence |
| Minimum lift | > 1.20 | Positive association above independence |

The minimum support is applied as an exact count of at least five studies. Itemsets are first extracted with a slightly lower support value, (5 - 0.5)/130, so that floating-point rounding cannot remove itemsets supported by exactly five studies, and are then filtered on the exact study count.

## Requirements

Use Python 3.10 or later. Install the dependencies from the replication directory:

```powershell
python -m pip install -r requirements.txt
```

The current tested environment uses pandas 2.3.3, NumPy 2.5.4, PyArrow 26.0.1, and mlxtend 0.23.1. The exact versions of each run are written to `Association_run_info.txt`.

## Running the script

Open a terminal in the directory containing the script and run:

```powershell
python mine_rules.py
```

The script reads `studies.csv`, prints the mined rules for each level, and writes:

```text
Association_mine_rules_output.csv
Association_mine_counts.csv
Association_run_info.txt
```

### Rule output

`Association_mine_rules_output.csv` contains the following columns:

| Column | Description |
|---|---|
| `level` | Mining level: `category` or `family` |
| `antecedent` | Rule antecedent |
| `consequent` | Rule consequent |
| `support_n` | Number of studies supporting the rule |
| `support_pct` | Support percentage |
| `confidence_pct` | Confidence percentage |
| `lift` | Lift value |

### Counts output

`Association_mine_counts.csv` contains one row per level with the following columns:

| Column | Description |
|---|---|
| `level` | Mining level: `category` or `family` |
| `n_studies` | Number of transactions (studies) |
| `n_frequent_itemsets` | Frequent itemsets with at least five studies |
| `n_rules_confidence` | Rules with confidence of at least 70% |
| `n_rules_lift` | Rules remaining after the lift filter (> 1.20) |
| `n_rules_single_consequent` | Rules remaining with a single-label consequent |
| `n_rules_1_to_1` | Rules with a single-label antecedent and consequent (the rules written to the output) |

### Run log

`Association_run_info.txt` records the Python, pandas, and mlxtend versions, the SHA-256 hash of `studies.csv`, and the thresholds used, so that a run can be compared with the reported results.

## Reproducibility

Run the script from the directory containing both `mine_rules.py` and `studies.csv`. With the supplied corpus, the script loads 130 studies and produces the following counts:

| Level | Frequent itemsets | Confidence >= 70% | Lift > 1.20 | Single-label consequent | Single-label antecedent and consequent |
|---|---:|---:|---:|---:|---:|
| `category` | 44 | 30 | 30 | 26 | 16 |
| `family` | 47 | 23 | 23 | 22 | 6 |

The output therefore contains 22 rules in total (16 at category level and 6 at family level). The SHA-256 hash of the supplied `studies.csv` is `025959171134e0ef0961929bf5be7f9bacec869f7cb1b3db9b135de96a73eb7b`.

Within each level, the output is sorted by decreasing lift, with ties broken by decreasing support and then by antecedent.
