# Cost and Selective-Context Evidence — token overhead, indexing cost, and the selective-context principle

This file documents the cost-related evidence reported by the primary studies of the
corpus. It supports the cost discussion of **Section 8.2** (Research Gaps) and the
design-guidance table of **Section 8.3**, where the selective-context principle is
the best-evidenced design conclusion of the review. Every value below is transcribed
from the primary study (via the per-study extraction registers in
`08_STUDY_EXTRACTION_REGISTERS/`); nothing is inferred or estimated.

> **Provenance.** All figures are as reported by the corresponding primary study.
> Token counts, latency, monetary cost, and compression ratios are quoted in the
> study's own unit and on the study's own benchmark; they are not normalized across
> studies.

---

## 1. The selective-context principle — nine independent primary sources

The corpus contains nine independent primary studies in which *selecting, pruning, or
compressing* the repository context—rather than passing more context—improved
accuracy, reduced cost, or both. Each row is a within-paper controlled comparison.

| Study | Citation key | Controlled comparison and reported effect |
|---|---|---|
| HCP | `ZhangHCP2025` | vs a Random-All baseline (random concatenation of the same files): +3.20 to +6.70 EM across six model scales, while cutting input from ≈ 50,000 to ≈ 8,000 tokens (≈ 6.25×) |
| SWE-agent | `YangSWEAgent2024` | 100-line viewer vs full file (+5.3); last-5-observations vs full history (+3.0); `edit` command vs bash (+7.7) |
| OrcaLoca | `YuOrcaLoca2025` | removing context pruning costs −4.30 |
| SWE-Pruner | `WangSWEPruner2026` | +1.2 to +1.4 pp with −23.1% to −38.3% tokens, −26.8% to −36.4% cost, −18.2% to −25.7% rounds |
| Repoformer | `WuRepoformer2024` | selective retrieval: −50% latency (up to −70%) with +0.50 to +1.32 EM |
| Agentless | `XiaDemystify2025` | skeleton vs complete file: +5.33% localization at −86.6% cost |
| AutoCodeRover | `ZhangAutoCodeRover2024` | AST representation vs flat file view: same resolution rate (19.00% vs 18.00% on Lite) with −85% tokens and −83% cost |
| LongCodeZip | `ShiLongCodeZip2025` | 4.3× compression; generation time 15.7 s → 6.6 s |
| RRG | `GaoRAG2024` | 126 → 64 tokens |

---

## 2. Offline / indexing cost

The cost of building the repository representation varies by five orders of magnitude
across the corpus, from a few seconds per instance to multi-day annotation with
terabyte-scale storage.

| Study | Citation key | Reported offline / indexing cost |
|---|---|---|
| Prometheus | `PanPrometheus2026` | 1.99 s per instance |
| RefTest | `ZhangRefTest2025` | ≈ 30 s per project |
| SpareCodeSearch | `Nguyen2025` | ≈ 10 min per dataset (MacBook M3 Air, 1 CPU / 8 GB) |
| CatCoder | `PanCATCODER2025` | 38.8 s cold start (~400k LOC); 1.56 s per query warm |
| CosFL | `QinFaultLoc2025` | 126.3 s and US$0.074 per bug |
| CGM | `TaoCGM2025` | ≥ 3 min per repository |
| RAP-Gen | `WangRAPGen2023` | 5–9 h (DPR); < 1 h (BM25) |
| Shen et al. (fused retrieval) | `Shen2025` | 103 h (summary LLM) vs 30 s (chunking) |
| Sedov et al. | `Sedov2025` | 3 h (Nomic 7B) vs 30 min (Qwen 0.6B) |
| RAG vs fine-tuning | `WangRAGvsFT2025` | 2 min (BM25) vs 19–37 min (neural) over 120,000 files; fine-tuning up to 41.4 h on 8× A100 |
| CoSrch | `XuCoSrch2025` | 70 min for 756,000 snippets |
| RepoHyper | `PhanRepoHyper2025` | 12 GPU-hours |
| MicroLoc | `Oskooei2025` | ≈ US$80 for 1.1M LOC |
| GraphCoder | `LiuGraphCoder2024` | index 102.4 MB; 1.0753 s per query |
| FastCoder | `ZhaoFastCoder2025` | ≈ 9 min (D_c, 0.9 GB) + ≈ 10 s (D_r, 60 KB–289 MB) |
| SWE-Gym | `PanSWEGym2025` | 200 h of human annotation + 10,000 CPU core-hours + 6 TB of Docker images |

The spread from **1.99 s** (Prometheus) to **6 TB of Docker images plus 200 h of
annotation** (SWE-Gym) is the corpus's strongest quantitative evidence that cost is a
first-class design variable rather than a constant.

---

## 3. Token overhead per operation

The number of tokens a system injects or consumes per operation ranges from zero
(parametric or logit-level integration) to nearly half a million.

| Study | Citation key | Tokens per operation |
|---|---|---|
| IRCoCo, FT2Ra, CodeBERT, Athena | `LiBolunIRCoCo2024`, `GuoFT2Ra2024`, `Feng2020`, `YanImpact2024` | 0 (parametric or logit-level) |
| Sedov et al. | `Sedov2025` | 128 |
| Hostnik et al. | `Hostnik2025` | 64–128 |
| RepoScope | `LiuRepoScope2025` | 3,679 |
| EnAgent | `TianEnsemble2026` | 22,000–27,000 (85% in the selection agent) |
| CODEMEM | `WangCodeMEM2026` | 52,600–107,800 per session |
| NEMOTRON-CORTEXA | `Sohrabizadeh2025` | 454,370 |
| Issue2Test | `NashidIssue2Test2026` | 471,730 |

---

## 4. First-party admissions of deployment-level cost problems

Two corpus studies state the cost problem explicitly in their own words; three
further studies supply the counter-examples showing the cost is reducible.

- **Empirical RAG study** (`YangEmpiricalRAG2025`): *"Retrieving similar code snippets
  for just one instance takes about 4 s … which is intolerable in a real-world code
  generation scenario."*
- **RepoCoder** (`ZhangRepoCoder2023`): *"improving time efficiency is another
  important topic that is out of the scope of our current paper."*
- **LongCodeZip / HCP / SWE-Pruner** (`ShiLongCodeZip2025`, `ZhangHCP2025`,
  `WangSWEPruner2026`) supply the counter-examples showing that the cost is reducible.

---

## Notes

- All 37 studies named above are corpus members with a full classification in
  `01_PER_STUDY_CLASSIFICATION.csv`; their citation keys match the manuscript
  bibliography (`Sedov2025` and the three counter-example studies of Section 4
  appear in more than one table).
- The nine selective-context studies of Section 1 are the controlled evidence behind
  the selective-context design conclusion; the cost profiles reported in the
  design-guidance table (`11_DECISION_TABLE.md`) are aggregated from the cost
  indicators reported across the corpus (Sections 2 and 3 above).
- Cost figures are reported per study in the unit the study uses; they are not
  commensurate across rows and should not be summed or averaged.
