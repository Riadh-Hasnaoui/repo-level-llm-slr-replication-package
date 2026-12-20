# Coding reliability (CODING_RELIABILITY)

This folder holds two related reliability analyses of the study classification. Both use a second,
independent coder (Coder B = Amal Tarifa); Coder B never saw Coder A's (Riadh Hasnaoui) labels.

- **Part A — general reliability on a 30-study sample** (dimensions D1 substrate, D3 navigation, P pipeline): the result the manuscript reports in Sec. 2.9 (κ = 0.92 / 0.96 / 0.85 for D1 / D3 / P).
- **Part B — blind two-pass recoding of the whole 130-study corpus** : Coder B codes P alone first, the sheet is locked, then she codes D3, so neither label can inform the other. This shows the D3↔P3 association (and the Table 11 rules) is reproducible from independently obtained labels, not a restatement of a coding rule.

Reproducible with the Python standard library only (Python 3.8+); no packages to install.

---

## Part A — 30-study three-dimension reliability

Coder B re-classified a sample of thirty studies (23 % of the corpus) along D1, D3 and P.

| Dimension | Cohen's κ |
|---|---|
| D1 (information substrate) | 0.918 |
| D3 (context navigation) | 0.958 |
| P (pipeline class) | 0.845 |
| **Mean** | **0.907** |

Six labels differed, all hybrid-system boundary calls, each resolved by discussion; no resolution
changed the direction of any distributional claim. Per-dimension figures with bootstrap 95 % CIs,
Gwet's AC1, per-category agreement and a sample-vs-corpus check are in `results/`.

Files: `compute_kappa_v2.py`, `double_coding_sheet_GOLD.csv` (Coder A, 30 studies),
`double_coding_sheet_BLANK.csv` (returned filled by Coder B), `results/` (the computed CSVs).

Reproduce (from this folder):

```bash
python3 compute_kappa_v2.py double_coding_sheet_BLANK.csv double_coding_sheet_GOLD.csv \
    --table ../01_PER_STUDY_CLASSIFICATION.csv --out-dir results
```

With the default bootstrap seed `20260101`, this reproduces `kappa_results.csv`,
`kappa_category_agreement.csv`, `label_pair_contingency.csv` and `sample_vs_corpus.csv` bit-for-bit;
`kappa_disagreements.csv` is regenerated with an empty `adjudicated_label` column (the deposited copy
shows the labels assigned after discussion).

---

## Part B — blind two-pass recoding of the 130-study corpus 

**The concern.** Coder A's agentic-navigation family (D3: N4, N14, N16; 35 studies) and the
agentic-loop pipeline class (P3; 35 studies) overlap in 33 studies. If the pipeline label had been
assigned with the navigation label in view, the overlap would restate the coding rule rather than
report a finding.

**The design.** Coder B codes **the whole 130-study corpus**, blinded:
1. **Pass 1 (P only).** All 130 studies are shuffled; Coder B fills only `P_pipeline`. She does not code navigation.
2. **Lock.** Her returned pass-1 sheet is fingerprinted (SHA-256) before pass 2 is released.
3. **Pass 2 (D3 only), after the lock.** She fills only `D3_navigation`.

Because P is fixed and locked before D3 is ever coded, a study's pipeline label cannot be influenced by
its navigation label. The union of the two contested lists — family (35) + P3 (35) − overlap (33) —
gives **37 contested studies**, the analysis core; the other **93 studies are controls** (split by
Coder A's pipeline label into 35 boundary controls, P2/P4/P5, and 58 P1 controls). If Coder B's P3
labels followed D3 or "agentic-sounding" text, she would also mark controls P3 — she marks none.

**What `analyze` reports** (`04_results/final/`):
- `agreement_by_subset.csv` — raw agreement, Cohen's κ (bootstrap 95 % CI, 5000 resamples, seed 20260101), Gwet's AC1 and the Landis–Koch band, for the 37 contested, the family (35), P3 (35), the 93 controls, and all 130. On the **37 contested** studies the blind recoding reaches **κ = 1.00 (37/37)** on both D3 and P; controls are D3 92/93 and P 90/93.
- `rule_replication.csv` — the D3→P3 rate for every D3 label, from Coder A's labels and from Coder B's blind P. N4→P3 holds at **22/22** under both; the Table 11 rules reproduce.
- `per_study_comparison.csv` — side-by-side Coder A / Coder B labels for every study, flagging divergences.
- `disagreements.csv` — the four control disagreements, with `adjudicated_label` and the discussion note filled in. There are **zero** disagreements on the 37 contested studies before adjudication.
- `values_for_reply.txt` — one value per placeholder used in the reply (K_D3 = K_P = 1.000 on the 37; N4 22/22; 0 false positives among 93 controls).

**Folder map**

| Folder / file | Contents |
|---|---|
| `00_author_only/` | `supplementary_classification_table_with_pubtype.csv` (Coder A's labels) and `AUTHOR_KEY_do_not_share.csv` (pseudonym → study key, and which rows are contested/control). Author-only during coding; included here for post-hoc transparency. |
| `01_send_to_coder_B_pass1/` | `pass1_P_only.csv` (P-only sheet, 130 shuffled rows) + `INSTRUCTIONS_CODER_B.md`. |
| `02_send_to_coder_B_pass2_AFTER_LOCK/` | `pass2_D3_only.csv` (D3-only sheet; released only after the pass-1 lock). |
| `03_returned_by_coder_B/` | `pass1_P_FILLED.csv` and `pass2_D3_FILLED.csv` (Coder B's returned sheets). |
| `04_results/final/` | `agreement_by_subset.csv`, `rule_replication.csv`, `per_study_comparison.csv`, `disagreements.csv`, `values_for_reply.txt`. |
| `scripts/` | `make_sheets.py` (builds the sheets deterministically, seed 20261218), `analyze.py` (agreement, rule replication, reply values). |
| `run_pipeline.py` | Single entry point: `selftest`, `step1` (build sheets), `lock`, `analyze`, `check`. |

**Reproduce.**

```bash
python3 run_pipeline.py selftest     # statistics self-test -> "Self-test passed"
python3 run_pipeline.py analyze      # recomputes 04_results/final/ from the returned sheets
```

`analyze` reproduces `agreement_by_subset.csv`, `rule_replication.csv`, `per_study_comparison.csv`
and the content of `values_for_reply.txt` from the two returned sheets plus the classification table;
`disagreements.csv` is regenerated with empty adjudication columns (the deposited copy records the
post-discussion adjudication). The blank sheets are reproduced by `python run_pipeline.py step1
--force` (same seed 20261218); `pass1_P_only.csv` and `AUTHOR_KEY_do_not_share.csv` regenerate byte-for-byte.

