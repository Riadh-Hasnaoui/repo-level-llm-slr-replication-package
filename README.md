# Research Data Deposit

**Repository-Level Code Representation for LLM-Based Software Engineering: A Systematic Literature Review and Design-Space Analysis**

Persistent identifier: https://doi.org/10.5281/zenodo.25464588

This deposit contains the data and replication materials for a systematic literature review of **130 primary studies** (2020–2026). It lets an independent reader reconstruct every quantitative result reported in the article directly from the deposited study-level classification.

---

## Contents

| File / folder | What it contains |
|---|---|
| `01_PER_STUDY_CLASSIFICATION.csv` | One row per primary study (130 rows). Columns: `System, CitationKey, D1, D2, D3, D4, T, P, G, TC, M, VenueYear, VenueEvidence`. Every row carries the study's nine classification labels, its citation key, and its publication-evidence class (124 A / 6 B). |
| `02_CATEGORY_DICTIONARY.md` | The definition of every code used in the classification (L1–L14, O1–O16, N1–N18, I1–I13, T1–T27, P1–P5, G1–G3, TC0–TC3, M0–M3) and its frequency. |
| `03_GLOSSARY.md` | Plain-language definitions of the classification dimensions and their aggregate families (4 navigation families, 5 task families). |
| `04_REPRODUCTION.md` | How to reproduce every published table, with the exact per-column totals and the `--tex` verification mode. |
| `05_ABLATION_AND_DELTA_EVIDENCE.md` | The controlled-comparison denominators (119 controlled, 118 same-backbone, 1 cross-model, 11 absolute-only) and the within-paper delta evidence. |
| `06_PUBLISHED_TABLES.md` | All distributional tables of the article, recomputed from the deposited table (each column sums to 130). |
| `07_REPORTING_BIAS_EVIDENCE.md` | The documented negative, null, and trade-off results that support the reporting-bias assessment. |
| `SEARCH_EXECUTION_RECORD.md` | The search execution record: the verbatim query strings, field scope, filters, execution dates, and per-source record counts for every source, with the PRISMA reconciliation. |
| `08_STUDY_EXTRACTION_REGISTERS/` | The 14 per-batch extraction registers: the study-by-study extraction sheet underlying the classification (task objective, benchmarks, backbones, reported metrics, within-paper ablations, and cost, for each of the 130 studies). |
| `09_CLASSIFICATION_EVIDENCE/` | Nine per-dimension evidence files (one for D1, D2, D3, D4, T, P, G, TC, M). Each lists every class of that dimension, its definition, a summary of the user-provided evidence motivating the class, its frequency, and the exact studies assigned to it — so any label can be traced to concrete studies. |
| `10_BENCHMARK_LANGUAGE_MAPPING.md` | Task-level benchmark mapping: for each of the 27 task categories (T1–T27) it gives the representative evaluation benchmarks, the languages of those benchmarks, and the task family, plus the frequency of the most-used public benchmarks (SWE-bench, CrossCodeEval). This is the "task-level benchmark mapping" cited in the Data Availability statement. Supports the benchmark-coverage figures of Section 8.2. |
| `supplementary_benchmark_mapping.csv` | The authoritative per-task benchmark inventory (T1–T27 → evaluation benchmarks) underlying `10_BENCHMARK_LANGUAGE_MAPPING.md`. |
| `11_DECISION_TABLE.md` | The design decision table of Section 8.3: the dominant substrate, navigation, workflow, memory and cost profile for each task family, with per-cell study counts recomputable from the CSV. |
| `12_INDUSTRIAL_EVIDENCE.md` | The six primary studies with industrial/large-organisation deployments (Mozilla+Ubisoft, Philips Healthcare, a 120,000-file industrial evaluation, Kuaishou, a 46-repository microservice codebase, WeChat), with their settings, scale, and classifications. Supports Section 8.2. |
| `13_QUALITY_ASSESSMENT.md` | The quality appraisal of the 130 included studies: the venue-evidence classes (124 Class A / 6 Class B / 0 Class C), the 18-item methodological-quality checklist with Y/P/N counts and weighted percentages, the quality bands, and the peer-reviewed-only sensitivity analysis. |
| `14_COST_AND_SELECTIVE_CONTEXT_EVIDENCE.md` | The cost evidence of the corpus: the nine controlled studies behind the selective-context principle, the offline/indexing cost reported by sixteen studies (from 1.99 s to 6 TB of Docker images), the per-operation token overhead (0 to 471,730 tokens), and the first-party admissions of deployment-level cost problems. Supports Sections 8.2 and 8.3. |
| `supplementary_classification_table_with_pubtype.csv` | The per-study classification with full venue detail (venue name, year, DOI, publication-evidence class A/B) for all 130 studies — the fully verifiable per-study table. |
| `ARM_REPLICATION/` | The association-rule mining replication package: `mine_rules.py`, `extend_full_design_space.py`, `requirements.txt`, the input corpus (`studies.csv`), and the mined rule and count files. |
| `CODING_RELIABILITY/` | The coding-reliability package. **Part A** (30-study, three dimensions): `compute_kappa_v2.py`, the two coding sheets, and `results/` (per-dimension κ with bootstrap CIs, per-category agreement, disagreements, sample-vs-corpus check). **Part B** (blind two-pass recode of all 130 studies, answering Reviewer 1 Comment 1 on D3–P dependence): `run_pipeline.py`, `00_author_only/`, `01_…`/`02_…` blind sheets, `03_returned_by_coder_B/`, `scripts/`, and `04_results/final/` (agreement by subset, D3→P3 rule replication, per-study comparison). On the 37 contested studies the blind recode reaches κ = 1.00 on both D3 and P, with zero false positives among 93 controls. |
| `quality_assessment_primary_studies/` | The full methodological-quality appraisal of the 130 studies: the 18-item checklist, the inter-rater reliability study (`qa_cohen_kappa.py`; band κ 0.83, mean item κ 0.65, raw median agreement 95.4 %), the two rater sheets and consensus sheet, the per-item and band κ outputs, and the peer-reviewed-only sensitivity analysis. See its `README.md`. |
| `reproduce_tables.py` | Recomputes all distributional tables from `01_PER_STUDY_CLASSIFICATION.csv`; with `--tex` it verifies them against the manuscript and prints `PASS/FAIL` per dimension. |
| `SHA256SUMS.txt` | Checksums of every deposited file. |

- `primary_studies_bibliography.bib`  
  BibTeX entries for the 130 primary studies included in the review.

- Excel workbooks  
  Workbooks used to generate the quantitative analyses, figures, and supporting
  findings reported in the article.

- Supplementary figures  
  Figures generated from the deposited workbooks.
---

## Reproducing the published results

```bash
# From the deposit root:
python3 reproduce_tables.py                 # recomputes all tables -> published_tables_regenerated.md
python3 reproduce_tables.py --tex ../article.tex   # verifies them against the manuscript (PASS/FAIL)
python3 ARM_REPLICATION/mine_rules.py              # reproduces the task/navigation/pipeline rule set
python3 ARM_REPLICATION/extend_full_design_space.py   # reproduces the full-design-space rule set
python3 CODING_RELIABILITY/compute_kappa_v2.py CODING_RELIABILITY/double_coding_sheet_BLANK.csv CODING_RELIABILITY/double_coding_sheet_GOLD.csv --table 01_PER_STUDY_CLASSIFICATION.csv --out-dir CODING_RELIABILITY/results   # reproduces the inter-coder agreement statistics
python3 CODING_RELIABILITY/run_pipeline.py analyze   # (Part B) recomputes the blind-recode results in 04_results/final/
python3 quality_assessment_primary_studies/qa_cohen_kappa.py quality_assessment_primary_studies/qa_rater1_bands.csv quality_assessment_primary_studies/qa_rater2_bands.csv qa_kappa   # reproduces the checklist reliability (κ)
```

`published_tables_regenerated.md` is not stored statically; running `reproduce_tables.py` regenerates it, so the deposited tables cannot drift from the deposited data.

---

## Data provenance

Each row of `01_PER_STUDY_CLASSIFICATION.csv` was extracted from the primary study and recorded against the definitions in `02_CATEGORY_DICTIONARY.md`; the study-by-study basis is in `08_STUDY_EXTRACTION_REGISTERS/`, and the per-class realisation of every label is in `09_CLASSIFICATION_EVIDENCE/`. Classification follows a mechanism-based rule: a study is assigned a label according to the mechanism the paper explicitly describes, not a capability that could be inferred in principle. The `VenueEvidence` column records the evidentiary class of each study's publication record (Class A = peer-reviewed venue evidenced; Class B = preprint-version record).

## Licence

The data and code in this deposit are released for research use under CC-BY-4.0 and the MIT licence, respectively.
