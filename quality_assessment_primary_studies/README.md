# Quality assessment of the primary studies — checklist, reliability, and sensitivity

The methodological-quality appraisal of the **130 included studies**: the 18-item
Kitchenham & Charters / ACM Empirical Standards checklist, its inter-rater reliability,
and the peer-reviewed-only sensitivity analysis. The full appraisal narrative, per-item
tables, and the E1–E4 concern-band contingency are in
`quality_assessment_primary_studies.md`.

## Checklist

Eighteen items over relevance, design/evaluation validity, internal and external
validity, transparency/artefacts, and positioning, scored **Y / P / N** (partial counted
as half) by two independent reviewers (Riadh Hasnaoui and Wided Lejouad Chaari) on all
130 studies before discussion; disagreements were resolved by discussion.

## Inter-rater reliability

| Level | Cohen's κ | Landis & Koch (1977) |
|---|---:|---|
| **Band-level E1–E4 concern (primary)** | **0.83** | almost perfect |
| **Mean over the 18 items** | **0.65** | substantial |
| E1 · E2 · E3 · E4 | 0.96 · 0.96 · 0.94 · 0.92 | almost perfect ×4 |
| B2 · B3 · C2 | 0.84 · 0.89 · 0.88 | almost perfect |
| Raw item-level agreement | median 95.4 % (range 89.2–99.2 %) | — |
| A1 · A2 | −0.01 · −0.02 | poor (prevalence effect: ≈ 100 % Yes) |

The near-zero κ on A1/A2 reflects a **prevalence effect** — both items are ≈ 100 % Yes, so
observed and expected agreement coincide — not reviewer disagreement; raw agreement on
those items is ≥ 95 %.

## Checklist aggregates

Mean weighted *Yes* rate **93.0 %** across the 130 studies; the weakest items were prompts
and hyper-parameters (80.8 %) and artifact replayability (83.1 %). Two studies (Sedov2025,
Nguyen2025; 1.5 %) fell below the pre-specified 60 % concern threshold on the transparency
block (E1–E4); no central conclusion depends on them alone. Restricting to the Class-A
subset (n = 124) changed the aggregates by at most one point (mean weighted *Yes*
93.0 % → 93.4 %; concern count 2 → 2).

## Files

- `qa_rater1_bands.csv` — rater 1, all 18 items, Y/P/N (pre-discussion), 130 rows.
- `qa_rater2_bands.csv` — rater 2, all 18 items, Y/P/N (pre-discussion), 130 rows.
- `qa_bands_consensus.csv` — post-discussion consensus scores and E1–E4 concern bands
  (101 / 27 / 2).
- `qa_cohen_kappa.py` — computes item-level κ (×18) and the E1–E4 band κ from the two
  rater sheets; also writes the per-item and confusion outputs.
- `qa_kappa_item_kappas.csv` — per-item P_o, P_e, κ, and Landis–Koch label.
- `qa_kappa_band_kappa.csv` — E1–E4 band κ (P_o, P_e, κ).
- `qa_kappa_confusion_matrix.csv` — 3×3 band contingency (rows = rater 1, cols = rater 2).
- `qa_kappa_result.csv` — summary of the headline κ values.
- `qa_weighted18.txt` — per-item weighted-*Yes* percentages and the 18-item mean (93.0 %).
- `quality_assessment_primary_studies.md` — the full appraisal document.

## Reproducing the reliability statistics

```bash
python3 qa_cohen_kappa.py qa_rater1_bands.csv qa_rater2_bands.csv qa_kappa
```

This regenerates `qa_kappa_item_kappas.csv`, `qa_kappa_band_kappa.csv`,
`qa_kappa_confusion_matrix.csv`, and `qa_kappa_result.csv` (verified to match the
deposited copies bit-for-bit).
