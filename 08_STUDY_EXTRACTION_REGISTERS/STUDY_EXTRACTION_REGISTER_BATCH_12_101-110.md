# STUDY EXTRACTION REGISTER — BATCH 12 (studies 101–110 of 130)

All values transcribed from the supplied extraction files. Parser-verified: 9/9 labels per file.

---

## BATCH-12 REGISTER TABLE

| # | Study | Bib key | L | O | N | I | T | P | G | TC | M | Ablation | Benchmark |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 101 | GRACE | `WangGRACE2025` | L6 | O10 | N9 | I1 | T1 | P1 | G1 | TC1 | M2 | **Yes** | CrossCodeEval Python; RepoEval-Updated Python |
| 102 | OpenHands | `WangOpenHands2025` | L10 | O4 | N4 | I2 | T2 | P3 | G1 | **TC3** | M1 | **Yes** | ML-Bench; GPQA; ProofWriter; SWE-bench Lite |
| 103 | RLCoder | `WangRLCoder2025` | L6 | O5 | N10 | I1 | T1 | P1 | G1 | TC1 | M2 | **Yes** | CrossCodeEval; RepoEval |
| 104 | SWE-Pruner | `WangSWEPruner2026` | L1 | O4 | N4 | I2 | T2 | P3 | G1 | TC0 | M1 | **Yes** | SWE-bench Verified; SWE-QA; Long Code QA |
| 105 | SWE-RL | `WeiSWERL2025` | L1 | O11 | N17 | I11 | T2 | **P4** | G1 | TC1 | M3 | **Yes** | SWE-bench Verified; HumanEval+; MATH; MMLU |
| 106 | Repoformer | `WuRepoformer2024` | L1 | O2 | N10 | I1 | T1 | P1 | G1 | TC0 | M2 | **Yes** | RepoEval; CrossCodeLongEval |
| 107 | Agentless | `XiaDemystify2025` | L12 | O15 | N18 | I1 | T2 | **P4** | G3 | TC0 | M2 | **Yes** | SWE-bench Lite |
| 108 | HYBRID-GYM | `XieHybridGym2026` | L10 | O4 | N4 | I2 | T23 | P3 | G1 | TC2 | M1 | **Yes** | SWE-bench Verified; SWT-bench; Commit-0 Lite |
| 109 | CoSrch | `XuCoSrch2025` | L6 | O1 | N1 | I1 | T7 | P1 | G1 | TC1 | M2 | **Yes** | CodeSearchNet Java/Python/JS/C |
| 110 | Athena | `YanImpact2024` | L6 | O9 | N1 | I9 | T15 | P1 | G1 | TC1 | M2 | **Yes** | Alexandria impact-analysis benchmark |

---

## 101. GRACE (`WangGRACE2025`) — ICSE 2026

- **L6 / O10 / N9 / I1 / T1 / P1 / G1 / TC1 / M2.**
- **O10** — persistent graph-based plan state (hierarchical code fusion).
- **N9** — fused retrieval (graph-guided + retrieved snippets).
- **Delta (Ablation = Yes, DeepSeek-V3, vs No RAG):**
  - CrossCodeEval Python: EM 32.85 vs 9.53 → **+23.32**; ES +19.16; Recall +6.22; F1 +10.87
  - RepoEval-Updated Python: EM 57.26 vs 29.45 → **+27.81**; ES +16.84; Recall +5.15; F1 +7.63
- **Cost:** indexing n/s (NVIDIA A6000); latency n/s (a complexity analysis identifies the
  cross-attention term O(n_q·n_r·d) as the bottleneck, without absolute timings);
  **token overhead 1 024 tokens — exactly 50 % of the 2 048-token window, split evenly between
  retrieved context and local context**.

---

## 102. OpenHands (`WangOpenHands2025`) — ICLR 2025

- **L10 / O4 / N4 / I2 / T2 / P3 / G1 / TC3 / M1.**
- **TC3 (Continuous)** — the sandboxed workspace stays synchronised with the repository.
- **M1 — episodic only**: the event stream (action + observation history) is injected at each step.
- **Delta (Ablation = Yes, same base models):**
  - ML-Bench Success Rate, gpt-4o-2024-05-13: 76.5 % vs (prompting + BM25) 26.2 % → **+50.3**
  - ML-Bench, gpt-4-1106-preview: 58.8 % vs 22.1 % → **+36.7**
  - **ML-Bench, gpt-3.5-turbo: 13.2 % vs 11.0 % → +2.2** ← **the gain collapses on the weakest
    backbone**
  - GPQA Diamond Accuracy: 51.8 % vs (Few-Shot CoT) 38.8 % → **+13.0**
  - ProofWriter Success Rate: 78.8 % vs 68.1 % → +10.7
- **Cost:** indexing n/s (mounted file system in a Docker sandbox);
  latency n/s in seconds but **≈ $1.10 per instance** (Claude 3.5 Sonnet, SWE-bench Lite);
  token overhead n/s (the full action/observation history is injected each step).

---

## 103. RLCoder (`WangRLCoder2025`) — ICSE 2025

- **L6 / O5 / N10 / I1 / T1 / P1 / G1 / TC1 / M2.**
- **N10** — adaptive retrieval selection (RL-trained retriever with a stop signal).
- **Delta (Ablation = Yes, DeepSeekCoder-7B, vs NoRetrieval):**
  CrossCodeEval Python EM 30.28 vs 9.46 → **+20.82**; ES +11.63;
  CrossCodeEval Java EM 26.09 vs 11.41 → **+14.68**; ES +3.50;
  RepoEval Line EM 48.75 vs 39.63 → **+9.12**; ES +7.48;
  RepoEval API EM 39.88 vs 30.44 → **+9.44**; ES +6.82.
- **Cost:** indexing n/s; latency n/s (single-round completion, no time values);
  token overhead n/s; training 20 epochs on 2× Tesla A100.

---

## 104. SWE-Pruner (`WangSWEPruner2026`) — 2026

- **L1 / O4 / N4 / I2 / T2 / P3 / G1 | TC0 | M1.**
- **Delta (Ablation = Yes) — the rare case where cost falls AND accuracy rises:**
  - **SWE-bench Verified, Claude Sonnet 4.5**: Success 72.0 % vs 70.6 % → **+1.4**;
    **Total tokens 0.701 M vs 0.911 M → −23.1 %**;
    **API cost $0.369 vs $0.504 → −26.8 %**; **Agent rounds 41.7 vs 51.0 → −18.2 %**
  - **SWE-bench Verified, GLM 4.6**: Success 56.6 % vs 55.4 % → **+1.2**;
    **tokens 0.488 M vs 0.791 M → −38.3 %**;
    **cost $0.035 vs $0.055 → −36.4 %**; rounds 36.6 vs 49.3 → **−25.7 %**
  - SWE-QA (Streamlink): Avg Score 8.59 vs 8.36 → +0.23; **tokens 557.1 K vs 611.2 K → −8.9 %**
  - Long Code QA (Qwen2.5-Coder-7B, 8× compression): **Accuracy 58.71 vs 54.05 → +4.66**
- **Cost:** indexing n/s (stateless middleware);
  **latency 102.00 ms time-to-first-token for an 8 192-token sequence — a 7.5× speedup over
  Qwen3-32B (1 188.67 ms)**;
  **token overhead: average 39.98 words per query (Goal Hint), median 24.00**.

---

## 105. SWE-RL (`WeiSWERL2025`) — NeurIPS 2025

- **L1 / O11 / N17 / I11 / T2 / P4 / G1 / TC1 / M3.**
- **O11** — native version control repository history (PR dataset from 4.6 M cloned repositories).
- **N17** — sequential two-phase divide-and-conquer navigation.
- **Delta (Ablation = Yes, same Agentless Mini scaffold):**
  - **Solve Rate SWE-bench Verified 41.0 % vs SFT 36.2 % → +4.8**
  - Repair Performance (Oracle Context) 34.8 vs SFT 29.6 → **+5.2**; vs Llama-3.3 MV 16.6 → **+18.2**
  - **Format Accuracy 95.6 % vs SFT 96.2 % → −0.6 %** ← **NEGATIVE**
  - Format Accuracy vs Llama-3.3 MV: +51.0 %
  - HumanEval+ pass@1 79.9 vs 76.2 → +3.7; MATH strict pass@1 73.7 vs 63.2 → **+10.5**;
    MMLU macro 86.82 vs 86.49 → **+0.33**
- **Cost:** indexing n/s (**4.6 M repositories cloned and processed**; 11 M unique PR instances,
  273 k high-quality PR seeds);
  latency n/s (the authors note *"each instance is very expensive to run"*);
  token overhead n/s (16 k context window, complete file contents in the prompt);
  **training 32 wall-clock hours on 512 NVIDIA H100 GPUs**.

---

## 106. Repoformer (`WuRepoformer2024`) — ICML 2024

- **L1 / O2 / N10 / I1 / T1 / P1 / G1 / TC0 / M2.**
- **Delta (Ablation = Yes, REPOFORMER-16B SelectiveT vs StarCoder-16B Always Retrieving):**
  RepoEval Line EM 61.75 % vs 61.25 % → **+0.50**; ES +1.10;
  RepoEval API EM 51.88 % vs 51.12 % → **+0.76**; ES +3.43;
  RepoEval Function UT 44.18 % vs 42.86 % → **+1.32**; ES +1.62;
  CrossCodeLongEval Chunk EM 49.18 % vs 47.90 % → **+1.28**; ES **+3.60**;
  CrossCodeLongEval Function ES +0.87.
- **Cost:** indexing n/s;
  **latency reduced by 50 % at threshold 0.4, with an overall inference speedup of up to 70 %**;
  **token overhead bounded by a hard 512-token truncation limit** for retrieved snippets.

> **Repoformer is the clearest single demonstration of the "selective retrieval" principle:**
> by retrieving *less*, it becomes both slightly more accurate and up to 70 % faster. It is the
> strongest primary-source support for a design recommendation the review can give.

---

## 107. Agentless (`XiaDemystify2025`) — Proc. ACM Softw. Eng. 2(FSE) 2025

- **L12 / O15 / N18 / I1 / T2 / P4 / G3 / TC0 / M2.**
- **O15** — hybrid hierarchical file-tree and dense vector index.
- **N18** — three-step hierarchical top-down refinement (files → classes/functions/variables →
  edit locations). **This is the article's only N18 (n = 1).**
- **Delta (Ablation = Yes, GPT-4o):**
  - Related Element Localization (contains GT): **Skeleton format 62.00 % vs complete file 56.67 %
    → +5.33 %**; **cost $0.02 vs $0.15 → −$0.13 (−86.6 %)**
  - Edit Location Localization: Hierarchical/Greedy 53.67 % vs direct-from-file-level 52.00 % →
    **+1.67 %**
  - End-to-End Resolution: Multi-samples 4×10 32.00 % vs merged-40 28.33 % → **+3.67 %**
  - File Level Localization: Combined 81.33 % vs prompting-only 78.67 % → **+2.66 %**
- **Cost:** indexing n/s; latency n/s (clock time);
  **$0.70 per issue**; **token overhead 78 165 tokens per issue resolved**.

---

## 108. HYBRID-GYM (`XieHybridGym2026`) — 2026

- **L10 / O4 / N4 / I2 / T23 / P3 / G1 | TC2 | M1.**
- **Delta (Ablation = Yes, same backbones, base model vs fine-tuned on synthetic tasks):**
  - **Qwen2.5Coder-32B**: Resolved % SWE-bench Verified 32.4 % vs 7.0 % → **+25.4**;
    **Localized % 75.4 % vs 45.6 % → +29.8**; **Non-Loop % 98.2 % vs 70.6 % → +27.6**;
    SWT-bench Verified +7.85; SWT-bench Lite +7.61; Commit-0 Lite +5.11
  - **Qwen2.5Coder-7B**: Resolved 15.0 % vs 1.8 % → **+13.2**;
    **Localized 62.4 % vs 4.4 % → +58.0**; **Non-Loop 97.6 % vs 60.4 % → +37.2**;
    SWT-bench Verified +2.31; SWT-bench Lite +2.18; Commit-0 Lite +5.74
- **Cost:** indexing n/s (native file-tree cloning, no retrieval index);
  **environment construction 0.07 ¢ per example — 16× lower than SWE-Smith**;
  latency n/s; token overhead n/s; **trajectory length 26.9–52.4 agent steps per task**.

---

## 109. CoSrch (`XuCoSrch2025`) — ACM TOSEM 2025

- **L6 / O1 / N1 / I1 / T7 / P1 / G1 / TC1 / M2.**
- **Delta (Ablation = Yes, full CoSrch vs "w/o OA-MDFF", same encoders):**
  - CSN-Java: MRR 69.36 vs 62.82 → **+6.54**; R@1 61.32 vs 53.34 → **+7.98**; R@5 +5.73;
    P@1 +7.98; P@5 +6.25
  - CSN-Python: MRR 75.95 vs 69.08 → **+6.87**; R@1 67.54 vs 59.33 → **+8.21**; R@5 +5.66;
    P@1 +8.21; P@5 65.62 vs 57.16 → **+8.46**
- **Cost:** **indexing 70 minutes for 756 000 code snippets** (Java or Python); A800-80G + 256 GB RAM;
  **latency 0.25 s per query** (10 candidates via ElasticSearch); **0.92 s/query on JavaScript,
  0.67 s/query on C**; token overhead n/s (dense 128-dim vectors, not prompt injection).

---

## 110. Athena (`YanImpact2024`) — Proc. ACM Softw. Eng. 1(FSE) 2024

- **L6 / O9 / N1 / I9 / T15 / P1 / G1 / TC1 / M2.**
- **I9** — non-parametric graph embedding propagation.
- **T15** — repository-level impact analysis.
- **Delta (Ablation = Yes, Athena (with propagation) vs Athena_GC (without), same GraphCodeBERT):**
  - Setting 1 (whole software system): mRR 60.32 % vs 52.38 % → **+7.94**;
    mAP 35.19 % vs 28.86 % → **+6.33**; Hit@10 81.48 % vs 73.87 % → **+7.61**
  - Setting 3 (outer class impacts): mRR 45.07 % vs 40.39 % → **+4.68**;
    mAP 23.41 % vs 21.43 % → **+1.98**; Hit@10 61.59 % vs 58.19 % → **+3.40**
- **Cost:** indexing n/s (a custom graph generator avoids internal compilation, improving
  efficiency/scalability over WALA or Soot, but no raw timings);
  latency n/s; token overhead **none** in the retrieval/ranking phase (non-parametric propagation
  rather than text prompting); initial encoding capped at **256 tokens**.

---
