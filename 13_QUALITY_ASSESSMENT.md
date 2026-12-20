# Quality Assessment of the Included Corpus

This file documents the quality appraisal of the 130 included primary studies: a venue-evidence appraisal and a short methodological-quality checklist, adapted from Kitchenham and Charters (2007) and the ACM Empirical Standards (Ralph et al., 2021). The appraisal qualifies the included corpus; it does not re-exclude any study (the exclusion criteria EC1–EC6 were applied before inclusion).

## 1. Venue-evidence appraisal

| Evidence class | n | % | Definition |
|---|---:|---:|---|
| Class A — peer-reviewed venue evidenced | 124 | 95.4 | The deposited record names a peer-reviewed venue |
| Class B — preprint-version record cited | 6 | 4.6 | Cited version is a preprint; satisfies IC3 Condition A or B |
| Class C — no venue evidence | 0 | 0.0 | No included study lacked venue evidence |
| **Total** | **130** | **100.0** | |

The six Class B studies are AGENTFL, GRACE, Prometheus, RepoSearcher, SWE-Exp, and SWE-Pruner. One (AGENTFL) satisfies Condition A (preprint older than 12 months, at least 50 citations); the other five satisfy Condition B (preprint at most 12 months old, evaluated on at least one standardized, publicly available benchmark with a documented evaluation protocol, e.g., SWE-bench, RepoEval, CrossCodeEval, RepoBench, or any comparable repository-level benchmark, and open reproducible artifacts).

## 2. Short checklist (n = 130)

Scale: Y / P / N (Yes / Partial / No). Partial counts as 0.5 in the weighted percentage. The denominator is the number of applicable items (N/A removed; no structural N/A at aggregate level). Two independent reviewers; disagreements resolved by discussion.

| Item | Description | Y | P | N | Weighted % Yes |
|---|---|---:|---:|---:|---:|
| A1 | Clear problem statement | 130 | 0 | 0 | 100.0 |
| A2 | Link to repository-level + LLM | 130 | 0 | 0 | 100.0 |
| A3 | Code scope described | 127 | 3 | 0 | 98.8 |
| B1 | Design fits claims | 128 | 2 | 0 | 99.2 |
| B2 | Evaluation reproducible | 118 | 10 | 2 | 94.6 |
| B3 | Relevant baselines | 110 | 15 | 5 | 90.4 |
| B4 | Appropriate metrics | 124 | 5 | 1 | 97.3 |
| C1 | Threats / limitations | 113 | 15 | 2 | 92.7 |
| C2 | Leakage / confounders | 101 | 21 | 8 | 85.8 |
| C3 | Sample size | 105 | 19 | 6 | 88.1 |
| D1 | Generalization stated | 114 | 14 | 2 | 93.1 |
| D2 | No over-claiming | 122 | 7 | 1 | 96.5 |
| E1 | Data / evaluation available | 104 | 20 | 6 | 87.7 |
| E2 | Code / GitHub available (mandatory for Condition B) | 108 | 14 | 8 | 88.5 |
| E3 | Hyperparameters / prompts | 90 | 30 | 10 | 80.8 |
| E4 | Replayability | 94 | 28 | 8 | 83.1 |
| F1 | Related work | 128 | 2 | 0 | 99.2 |
| F2 | Distinct contribution | 125 | 5 | 0 | 98.1 |

Weighted % Yes = (Y + 0.5·P) / (Y + P + N) × 100. Mean over the 18 items = **93.0 %**.

## 3. Quality bands (per-study weighted % Yes)

| Band | n | % of corpus |
|---|---:|---:|
| ≥ 80 % (solid) | 101 | 77.7 |
| 60–79 % (acceptable) | 27 | 20.8 |
| < 60 % (concern) | 2 | 1.5 |
| **Total** | **130** | **100.0** |

The two concern studies (Sedov et al.; Nguyen et al.; both ASEW short papers) fall below the 60 % threshold only on transparency items E3/E4 while satisfying inclusion criteria IC1–IC3; no central conclusion depends on them.

## 4. Sensitivity analysis (peer-reviewed subset only)

| Metric | S0 (n = 130) | S1 (n = 124) | Δ |
|---|---:|---:|---:|
| Included studies | 130 | 124 | −6 |
| Mean checklist weighted % Yes | 93.0 | 93.4 | +0.4 |
| Concern studies (< 60 %) | 2 | 2 | 0 |
| E2 open artifacts, mean % | 88.5 | 87.9 | −0.6 |

The largest deviation across the eight headline distributional claims recomputed on the Class-A subset is 2.7 percentage points; no claim changes direction.

## References

- Kitchenham, B., & Charters, S. (2007). *Guidelines for Performing Systematic Literature Reviews in Software Engineering* (EBSE Technical Report v2.3).
- Ralph, P., et al. (2021). Empirical Standards for Software Engineering Research. arXiv:2010.03525.
- Page, M. J., et al. (2021). The PRISMA 2020 statement. *BMJ*, 372, n71.
