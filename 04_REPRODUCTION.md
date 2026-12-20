# Reproduction of the published tables

Every distributional table reported in the article can be recomputed from `01_PER_STUDY_CLASSIFICATION.csv`. Each dimension is a single-label classification, so the counts of any column sum to the corpus size (130).

## Column totals (each column sums to 130)

| Dimension | Categories | Sum of counts |
|---|---:|---:|
| D1 Information Substrate | 14 | 130 |
| D2 Organization & Indexing | 16 | 130 |
| D3 Context Navigation | 18 | 130 |
| D4 Context Integration | 13 | 130 |
| SE Task Taxonomy | 27 | 130 |
| Functional Pipeline | 5 | 130 |
| Memory Granularity | 3 | 130 |
| Temporal Consistency | 4 | 130 |
| Memory Type | 4 | 130 |

> **Where to see the per-class counts.** The per-code definitions and frequencies are in `02_CATEGORY_DICTIONARY.md`; the full distributional tables are in `06_PUBLISHED_TABLES.md`; and the per-class study assignment (which studies realize each label) is in `09_CLASSIFICATION_EVIDENCE/`. This file does not repeat those tables.

## Reproducing the tables

```bash
# Recompute all nine distributional tables from the deposited CSV:
python3 reproduce_tables.py
# -> writes published_tables_regenerated.md

# Verify the deposited CSV against the manuscript tables (PASS/FAIL per dimension):
python3 reproduce_tables.py --tex <path-to-article.tex>
```

The verify mode compares each recomputed column against the manuscript's own tables and reports `PASS` per dimension when they match, or the exact mismatching counts otherwise. The expected result on the deposited data is nine `sum = 130` lines and `OVERALL: ALL CHECKS PASSED`.
