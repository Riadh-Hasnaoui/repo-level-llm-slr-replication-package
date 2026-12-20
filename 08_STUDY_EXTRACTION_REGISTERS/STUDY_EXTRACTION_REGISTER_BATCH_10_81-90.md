# STUDY EXTRACTION REGISTER — BATCH 10 (studies 81–90 of 130)

All values transcribed from the supplied extraction files. Parser-verified: 9/9 labels per file.

---

## BATCH-10 REGISTER TABLE

| # | Study | Bib key | L | O | N | I | T | P | G | TC | M | Ablation | Benchmark |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 81 | CosFL | `QinFaultLoc2025` | L10 | O1 | N16 | I2 | T13 | P3 | G2 | TC2 | M3 | **Yes** | Defects4J; GrowingBugs |
| 82 | Relative-positional chunking (WSPR) | `Rahman2025` | L1 | O6 | N2 | I1 | T1 | P1 | G1 | TC1 | M3 | **No** | JetBrains Research Context Collection Competition |
| 83 | SpecRover | `RuanSpecRover2025` | L10 | O5 | N4 | I2 | T2 | P3 | G3 | TC0 | M3 | **No** | SWE-bench Full (2294) / Lite (300) |
| 84 | Context filtering | `Sedov2025` | L7 | O1 | N7 | I1 | T1 | P1 | G3 | TC1 | M2 | **No** | JetBrains/Mistral competition leaderboards |
| 85 | Adaptive segmentation + fused retrieval | `Shen2025` | L7 | O6 | N9 | I1 | T1 | P1 | G1 | TC1 | M2 | **Yes** | CrossCodeEval |
| 86 | CatCoder | `PanCATCODER2025` | L6 | O5 | N2 | I1 | T1 | P1 | G1 | TC1 | M2 | **Yes** | RepoCoder baseline (CodeLlama-13B-Instruct) |
| 87 | RETE | `ParasaramRete2023` | L6 | O10 | N2 | I6 | T14 | P2 | G2 | TC1 | M3 | **Yes** | BG107; Defects4J |
| 88 | MANIPLE (fact selection) | `ParasaramFact2025` | L9 | O4 | N12 | I1 | T14 | P1 | G1 | TC0 | M2 | **Yes** | BGP157PLY2 (GPT-3.5-Turbo) |
| 89 | RepoHyper | `PhanRepoHyper2025` | L6 | O3 | N13 | I1 | T1 | P1 | G1 | TC0 | M2 | **Yes** | RepoBench (EECC) |
| 90 | AGENTFL | `QinAgentFL2025` | L10 | O13 | N16 | I12 | T26 | P3 | G3 | TC2 | M3 | **Yes** | Defects4J-V1.2.0 |

---

## 81. CosFL (`QinFaultLoc2025`) — ACM TOSEM 2025

- **L10 / O1 / N16 / I2 / T13 / P3 / G2 / TC2 / M3.**
- **Delta (Ablation = Yes, same DeepSeek-V2.5, vs "w/o Module Context"):**
  - **Top1 324 vs 244 → +80**
  - **Top5 532 vs 531 → +1** ← **near-null**
  - **Top10 566 vs 598 → −32** ← **NEGATIVE** (the baseline finds more bugs in the wider window)
  - MFR 14.15 vs 14.38 → −0.23 (improvement); MAR 14.97 vs 15.15 → −0.18 (improvement)
- **Cost:** **indexing 126.3 s per bug**; **indexing compute $0.074 per bug**;
  **latency 12.7 s per bug** (localization phase only; total 144.5 s and $0.076 per bug);
  token overhead n/s. The authors note the index "can be incrementally updated rather than rebuilt".

---

## 82. Relative-positional chunking (`Rahman2025`) — ASE 2025

- **L1 / O6 / N2 / I1 / T1 / P1 / G1 / TC1 / M3.**
- **N2** — rule-based traversal (prev/next chunk neighbours).
- **TC1** — *"we opted for a one-phase preprocessing step on the repository"*.
- **Delta (Ablation = No — competition entry, absolute scores only):**
  chrF **0.660** (Kotlin) and **0.636** (Python) on the JetBrains Research Context Collection
  Competition benchmark.
- **Cost:** all fields n/s; the authors acknowledge that *"memory footprint and time needed to
  aggregate the relevant context"* are metrics to evaluate in future work. Top-30 chunks retrieved.

---

## 83. SpecRover (`RuanSpecRover2025`) — ICSE 2025

- **L10 / O5 / N4 / I2 / T2 / P3 / G3 / TC0 / M3.**
- **Delta (Ablation = No — and the reason is stated explicitly in the extraction):**
  *"While it notes a '50% improvement' over its predecessor AutoCodeRover, the two systems used
  different LLM backbones, which prevents isolating the impact of the representation method alone."*
  → **This is a multi-variable comparison, not a same-LLM ablation.** The paper itself flags it.
  Absolute scores: Resolved 19.31 % (443/2294) on SWE-bench Full, 31.00 % (93/300) on Lite;
  Reviewer Accuracy 64.7 %, Precision 50.0 %, Recall 61.9 %.
- **Cost:** indexing n/s (dynamic agentic search, no pre-computed index);
  **latency 362 s per issue (Full), 309 s per issue (Lite)**;
  **$0.72 per issue (Full), $0.65 (Lite)**.

> **Note — a reported improvement whose baseline used a different backbone.** Under
> the review's convention (same-backbone comparisons are the stronger evidence),
> this study is classified in the weaker cross-model stratum.

---

## 84. Context filtering (`Sedov2025`) — IEEE 2025

- **L7 / O1 / N7 / I1 / T1 / P1 / G3 / TC1 / M2.**
- **G3** — two chunk types: max-length chunks (up to 1024 tokens, newline-split) and
  function-level segments, plus a 128-token distilled NL task description.
- **Delta (Ablation = No — absolute leaderboard scores only):**
  - Python public leaderboard avg ChrF 0.7469 (Mellum 0.6950, Codestral 0.8034, Qwen 0.7424)
  - Kotlin public 0.6590 (Mellum 0.6115, Codestral 0.7139, Qwen 0.6515)
  - Python private 0.734; Kotlin private 0.731
  - **The proposed system is below Codestral on every split.**
- **Cost:** **indexing 3 h (Nomic 7B) vs 30 min (Qwen 0.6B)** on the Python practice-phase data
  (47 repositories); **query processing 30 min vs 4 min**;
  **latency < 1 min per query on an A40-class GPU**;
  **token overhead 128-token cap for the generated NL task description, within a 16 384-token
  budget (< 1 %)**.

---

## 85. Adaptive segmentation + fused retrieval (`Shen2025`) — Empirical Software Engineering 2026

- **L7 / O6 / N9 / I1 / T1 / P1 / G1 / TC1 / M2.**
- **N9** — fused retrieval (textual + functional similarity).
- **Delta (Ablation = Yes, DeepSeek-Coder-7B on CrossCodeEval, vs textual-only "w/o FSR"):**
  Code Matching Python 33.51 vs 28.37 → **+5.14**; Java 31.42 vs 24.92 → **+6.50**;
  Edit Similarity Python +2.48; Java +3.00;
  ID Match EM Python 45.03 vs 38.72 → +6.31; F1 +4.24;
  ID Match EM Java 40.95 vs 34.22 → **+6.73**; F1 +4.08.
- **Cost:** **indexing 103 hours for functional summarization vs 30 seconds for chunking** (Python
  dataset) — the LLM-based summarization dominates offline cost by four orders of magnitude;
  NVIDIA RTX A6000;
  **latency 11.58 minutes total for DeepSeek-1.3B inference over the full Python test set (2665
  examples)**;
  **token overhead 4096 tokens (50 % of the 8192-token window for DeepSeek models)**.

---

## 86. CatCoder (`PanCATCODER2025`) — ACM TOSEM 2025

- **L6 / O5 / N2 / I1 / T1 / P1 / G1 / TC1 / M2.**
- **Delta (Ablation = Yes, same CodeLlama-13B-Instruct, vs RepoCoder):**
  - Java: compile@1 71.9 % vs 63.0 % → **+8.9**; compile@3 +10.7; compile@5 +10.2;
    pass@1 44.7 % vs 41.0 % → **+3.7**; pass@3 +7.1; pass@5 +8.5
  - Rust: compile@1 65.1 % vs 63.7 % → **+1.4**; compile@3 +2.1; compile@5 +2.5;
    pass@1 52.7 % vs 49.4 % → **+3.3**; pass@3 +2.5; pass@5 +2.9
  - **Java CodeBLEU 0.56 vs 0.57 → −0.01** ← **NEGATIVE**
  - **Rust CodeBLEU 0.44 vs 0.46 → −0.02** ← **NEGATIVE**
  - Paper: *"outperforms the RepoCoder baseline by up to 14.44 % and 17.35 % in compile@k and
    pass@k"*; *"while CodeBLEU scores are slightly lower than the baseline, the execution-based
    metrics indicate significantly higher utility."*
- **Cost:** **cold start 38.8 s** (closure-compiler, ~400k LOC); after warm-up, retrieval 1.08 s,
  type-context extraction 1.32 s, **total prompt construction 1.56 s per query**;
  token overhead n/s (chunk sizes 1 000–2 000 tokens, max output 512 tokens).

---

## 87. RETE (`ParasaramRete2023`) — ICSE 2023

- **L6 / O10 / N2 / I6 / T14 / P2 / G2 / TC1 / M3.**
- **Delta (Ablation = Yes, same CodeBERT, CDU-chain representation):**
  - Fraction Searched (Python) 0.033 vs 0.232 → **−0.199** (lower is better)
  - Fraction Searched (C) 0.028 vs 0.260 → **−0.232**
  - vs DU-chain ablation 0.033 vs 0.18 → **−0.147**
  - Correct patches (BG107) 25 vs 22 → **+3**
  - **Plausible patches 31 vs 31 → delta = 0** ← **NULL**
- **Cost:** indexing n/s (template graph constructed "lazily" during repair);
  hardware 2.7 GHz CPU, 16 GB RAM, RTX 3070M;
  **latency 0.65 s per query** (vs 0.004 s for a Random Forest baseline — a 160× slowdown);
  **token overhead 512 tokens** (CodeBERT window; naive interleaving would give 5692 × 34 ≫ 512).

---

## 88. MANIPLE — fact selection (`ParasaramFact2025`) — 2025

- **L9 / O4 / N12 / I1 / T14 / P1 / G1 / TC0 / M2.**
- **L9** — static-dynamic-external fact (issue text, error information, code, and external facts).
- **N12** — statistical bug-tailored selection.
- **Delta (Ablation = Yes, GPT-3.5-Turbo, BGP157PLY2, vs fixed fact sets T0–T3):**
  - #fixed (plausible) 88 vs T0 (buggy function only) 44 → **+44**; vs T3 (function + error info) 66 → **+22**
  - Correct 37 vs T3 31 → **+6**; vs T0 7 → **+30**
  - **Correct % 42 % vs T3 47 % → −5 %** ← **NEGATIVE** (lower *precision* despite more fixes)
  - Correct % 42 % vs T0 16 % → +26 %
  - Paper: *"MANIPLE repaired 17 % more bugs."*
- **Cost:** indexing n/s; latency n/s; token overhead n/s;
  **total reproduction cost $479 (GPT-3.5) + $269 (llama3-70B)**.

---

## 89. RepoHyper (`PhanRepoHyper2025`) — FORGE 2025

- **L6 / O3 / N13 / I1 / T1 / P1 / G1 / TC0 / M2.**
- **N13** — search-expand-refine navigation.
- **Delta (Ablation = Yes, same backbones GPT-3.5-Turbo / DeepSeek-Coder-33B, vs RepoCoder):**
  - Average across all settings: **EM +4.1**; **CodeBLEU +5.6**
  - GPT-3.5-Turbo (XF-F): EM 52.76 % vs 48.73 % → **+4.03**; CodeBLEU 61.49 vs 57.62 → +3.87
  - GPT-3.5-Turbo (XF-R): EM 64.06 % vs 59.55 % → **+4.51**; CodeBLEU +4.17
  - DeepSeek-Coder-33B (XF-F): EM 49.49 % vs 45.47 % → +4.02; CodeBLEU +4.16
  - DeepSeek-Coder-33B (XF-R): EM 59.03 % vs 56.24 % → **+2.79**; CodeBLEU +2.75
- **Cost:** **indexing compute 12 GPU-hours** (Link Predictor training, 2× A100, 6 h) on the
  RepoBench-R training set; per-repository indexing time n/s; latency n/s; token overhead
  dynamically selected to fill the context window.

---

## 90. AGENTFL (`QinAgentFL2025`) — IEEE TSE 2025

- **L10 / O13 / N16 / I12 / T26 / P3 / G3 / TC2 / M3.**
- **T26** — project-level fault localization.
- **O13** — global shared message pool (multi-agent).
- **Delta (Ablation = Yes, same LLM, vs ChatGPTOchiai on Defects4J-V1.2.0):**
  - **Top-1 157 vs 121 → +36** (+29.8 %); Top-3 183 vs 168 → +15; Top-5 187 vs 172 → +15
  - Internal ablation (w/o Test Failure Analysis): **Top-1 157 vs 125 → +32**; Top-3 +35; Top-5 +35
- **Cost:** indexing n/s (on-demand program analysis, no offline index);
  **latency 97 s per bug**;
  **token overhead ≈ 24 667 per bug** (computed from $0.074 at $0.003/1k tokens).

---
