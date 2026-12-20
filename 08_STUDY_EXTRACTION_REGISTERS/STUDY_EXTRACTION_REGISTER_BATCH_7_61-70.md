# STUDY EXTRACTION REGISTER — BATCH 7 (studies 61–70 of 130)

All values transcribed from the supplied extraction files. Parser-verified: 9/9 labels per file.

---

## BATCH-7 REGISTER TABLE

| # | Study | Bib key | L | O | N | I | T | P | G | TC | M | Ablation | Benchmark |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 61 | GraphCoder | `LiuGraphCoder2024` | L6 | O5 | N11 | I1 | T1 | P1 | G1 | TC1 | M2 | **Yes** | RepoEval (Python/Java, line & API level) |
| 62 | CODEXGRAPH | `LiuCodexGraph2025` | L6 | O3 | N4 | I2 | T10 | P3 | G1 | TC2 | M3 | **Yes** | CrossCodeEval Lite; SWE-bench Lite; EvoCodeBench |
| 63 | RepoScope | `LiuRepoScope2025` | L6 | O9 | N11 | I1 | T1 | P1 | G1 | TC1 | M2 | **Yes** | CoderEval; DevEval; RepoEval |
| 64 | ReACC | `LuReACC2022` | L6 | O6 | N1 | I1 | T1 | P1 | G1 | TC1 | M2 | **Yes** | CodeXGLUE PY150/JavaCorpus; CodeNet |
| 65 | RPG-Encoder | `LuoRPGEncoder2026` | L8 | O10 | N4 | I2 | T16 | P3 | G3 | TC2 | M3 | **Yes** | SWE-bench Verified; repository reconstruction |
| 66 | RPG / ZeroRepo | `LuoRPG2026` | L10 | O10 | N4 | I10 | T17 | P3 | G3 | **TC3** | M3 | **Yes** | MLKit-Py; EpiCoder Feature Tree (1.5M nodes) |
| 67 | LingmaAgent | `MaLingma2025` | L8 | O10 | N14 | I2 | T2 | P3 | G3 | TC0 | M3 | **Yes** | SWE-bench Lite |
| 68 | SWE-GPT | `MaSWEGPT2025` | L13 | O4 | N16 | I6 | T2 | P3 | G3 | TC2 | M3 | **Yes** | SWE-bench Verified; SWE-bench Lite |
| 69 | RepoSearcher | `MaDeepSearch2025` | L6 | O4 | N4 | I6 | T2 | P3 | G1 | TC0 | M1 | **Yes** | function- and file-level localization |
| 70 | Code Summarization Beyond Function Level | `MakharevSumm2025` | L8 | O1 | N1 | I1 | T7 | P1 | G1 | TC1 | M2 | **Yes** | Modified CodeSearchNet; Modified ClassEval |

---

## 61. GraphCoder (`LiuGraphCoder2024`) — ASE 2024

- **L6 / O5 / N11 / I1 / T1 / P1 / G1 / TC1 / M2.**
- **O5** — hybrid structured dependency graph (code context graph) + lexical snippet corpus.
- **N11** — similarity + dependency-based navigation (coarse-to-fine over the context graph).
- **Delta (Ablation = Yes, vs No RAG, GPT-3.5-Turbo-Instruct):**
  - Python line-level: Code Match EM 46.60 vs 33.10 → **+13.50**; ES +9.14; ID-EM +13.45; ID-F1 +9.40
  - Python API-level: Code Match EM 45.25 vs 27.75 → **+17.50**; ES +10.26; ID-EM **+17.90**; ID-F1 +11.37
  - Java line-level: Code Match EM 50.60 vs 43.20 → **+7.40**; ES +2.93; ID-EM +7.10; ID-F1 +3.69
  - Java API-level: Code Match EM 61.57 vs 37.95 → **+23.62**; ES +10.75; ID-EM **+23.02**; ID-F1 +13.89
  - **Average vs sliding-window RAG baselines: Code Match EM +6.06; Identifier Match EM +6.23**
- **Cost (fully reported — rare):**
  **index size 102.4 MB** for the statement-level context database (23 560 entries);
  **latency 1.0753 s per query** (avg retrieval over 8 000 tasks) — **≈ 4.5× faster than vanilla
  sliding-window RAG (4.73 s)**;
  **token overhead 1 907.95 tokens** (2 666.13 − 758.18), **exactly 50 % of the context window**;
  statement-level indexing reduces entries by **79.5 %** vs line-level sliding windows;
  RepoCoder comparison: up to 7.7k input tokens.

---

## 62. CODEXGRAPH (`LiuCodexGraph2025`) — NAACL 2025

- **L6 / O3 / N4 / I2 / T10 / P3 / G1 / TC2 / M3.**
- **O3** — relational code graph (code graph database).
- **Delta (Ablation = Yes, vs NO RAG):**
  - **GPT-4o**: CrossCodeEval Lite EM 27.90 vs 10.80 → **+17.10**; ES +8.62; ID-EM **+18.90**;
    ID-F1 +12.86; EvoCodeBench Pass@1 36.02 vs 27.83 → **+8.19**;
    **Recall@1 11.87 vs 11.79 → +0.08** ← **near-null**
  - **DeepSeek-Coder-V2**: EM 20.20 vs 11.70 → +8.50; ES +2.41; ID-EM +11.20; ID-F1 +7.03;
    Pass@1 +2.15; Recall@1 +0.97
  - **Qwen2-72b-Instruct**: **EM 5.00 vs 8.20 → −3.20**;
    **ID-EM 9.10 vs 13.0 → −3.90**; **ID-F1 −0.48**;
    **EvoCodeBench Pass@1 14.62 vs 19.34 → −4.72**;
    **Recall@1 8.60 vs 11.34 → −2.74**;
    ES +1.83 only.
    The paper attributes the regression to the "complexity and fragility" of the agent workflow
    with less reasoning-capable models.
- **Cost:** **indexing 72.2 s on CrossCodeEval; 5 h 12 min on SWE-bench** (Django-scale);
  **token overhead 22.16k (CrossCodeEval), 102.25k (SWE-bench), 24.49k (EvoCodeBench)** — the
  paper attributes the SWE-bench figure to the "uncontrollable length of query outcomes".

---

## 63. RepoScope (`LiuRepoScope2025`) — ICSE 2026

- **L6 / O9 / N11 / I1 / T1 / P1 / G1 / TC1 / M2.**
- **O9** — integrated hybrid graph-vector-lexical index (unified RSSG repository semantic structure
  graph + sliding-window fragments).
- **Delta (Ablation = Yes, vs "Direct" = no retrieved context, same backbones):**
  - **CoderEval (Python subset)** pass@1: GPT-4o mini 44.93 vs 20.29 → **+24.64**;
    Claude-3.5-Haiku 55.07 vs 26.09 → **+28.98**; Qwen3-235B-A22B 49.28 vs 23.19 → +26.09;
    DeepSeek-V3 59.42 vs 28.02 → **+31.40**
  - **DevEval** pass@1: GPT-4o mini 26.18 vs 7.69 → **+18.49**; Claude-3.5-Haiku 41.56 vs 11.71 →
    **+29.85**; Qwen3-235B 30.02 vs 10.56 → +19.46; DeepSeek-V3 35.82 vs 12.40 → +23.42
  - **RepoEval (API-level)** EM (DeepSeek-V3) — values truncated in extraction.
- **Cost:** indexing n/s; latency n/s;
  **token overhead: average 3 679 tokens** against a 4 096-token maximum prompt length.

---

## 64. ReACC (`LuReACC2022`) — ACL 2022

- **L6 / O6 / N1 / I1 / T1 / P1 / G1 / TC1 / M2.**
- **G1** — fixed-length code fragments (chosen to preserve token-level lexical copying).
- **TC1** — *"E_C encodes each code fragment in the retrieval database C and builds indexes for them"*;
  no update mechanism.
- **Delta (Ablation = Yes, same CodeGPT-adapted generator):**
  - CodeXGLUE PY150: Perplexity 2.311 vs 2.404 → **−0.093**; EM 46.26 % vs 42.37 % → **+3.89**;
    ES 74.41 vs 71.59 → +2.82
  - CodeXGLUE JavaCorpus: PPL 3.327 vs 3.369 → **−0.042**;
    **EM 30.70 % vs 30.60 % → +0.10** ← **near-null**; ES 64.73 vs 63.45 → +1.28
  - **CodeNet Python (specific domain): EM 64.74 % vs 46.38 % → +18.36**; ES 84.93 vs 74.10 → **+10.83**
- **Cost:** all four fields n/s (training 30 epochs retriever, 10–30 epochs generator).

---

## 65. RPG-Encoder (`LuoRPGEncoder2026`) — Microsoft Research Asia 2026

- **L8 / O10 / N4 / I2 / T16 / P3 / G3 / TC2 / M3.**
- **O10** — persistent graph-based plan state.
- **T16** — unified repository comprehension and reconstruction.
- **Delta (Ablation = Yes, identical backbones):**
  - *Repository Understanding, Claude-4.5-Sonnet vs OrcaLoca*: Acc@1 function 79.8 vs 74.5 → **+5.3**;
    Acc@5 function 93.7 vs 79.3 → **+14.4**; Precision +6.9; Recall +10.7;
    Acc@1 file 90.5 vs 87.2 → +3.3; Acc@5 file 97.6 vs 96.5 (Agentless) → **+1.1**
  - *GPT-5*: Acc@5 function 87.8 vs 76.2 (CoSIL) → **+11.6**; Acc@1 function 71.9 vs 59.6 (OrcaLoca) → **+12.3**
  - *Repository Reconstruction, GPT-5-mini vs ZeroRepo-Doc*: Coverage 98.5 vs 74.2 → **+24.3**;
    Pass Rate 86.0 vs 52.6 → **+33.4**; Vote Accuracy 97.7 vs 71.4 → +26.3;
    **Code Volume 550 432 vs 125 625 tokens → +424 807 tokens**
  - *Internal feature ablation, GPT-4o*: Acc@1 function 50.5 vs 43.1 (w/o Features) → **+7.4**;
    Acc@1 file 69.2 vs 58.4 (w/o Dependency) → **+10.8**
- **Cost (important — incremental maintenance):**
  **~495 K tokens for initial one-time build**; cumulative maintenance over ~30 commits
  **633 K tokens vs 14.7 M tokens for full rebuilds → −95.7 %**;
  **$0.22 per instance (GPT-5), $1.32 per instance (Claude-4.5)**;
  **6.34 interaction steps per task (GPT-5), 16.75 (Claude-4.5)**;
  baseline comparison: 7 320 files and > 2.5 M tokens for comparable documentation.

---

## 66. RPG / ZeroRepo (`LuoRPG2026`) — 2026

- **L10 / O10 / N4 / I10 / T17 / P3 / G3 / TC3 / M3.**
- **T17** — autonomous repository generation from scratch.
- **TC3 (Continuous)** — an evolving repository planning graph maintained during generation.
- **O10** — persistent graph-based plan state; **index size 1.5 million nodes** (EpiCoder Feature
  Tree knowledge base used for planning).
- **Delta (Ablation = Yes, o3-mini, MLKit-Py):**
  - *Structured RPG vs unstructured baseline (Table 6)*: Functional Coverage 95.7 % vs 59.6 % →
    **+36.1**; Functional Novelty 7.9 % vs 0.0 % → **+7.9**;
    Source File Count 266 vs 31 → **+235 files**; LOC 31 596 vs 3 559 → **+28 037 LOC**;
    Generated Tokens 351 554 vs 37 056 → **+314 498 tokens**
  - *Graph-guided vs unguided localization (Table 4)*: Integration Testing 6.2 vs 13.3 steps →
    **−7.1**; Incremental Development 6.8 vs 10.8 → **−4.0**; Debugging 5.8 vs 8.5 → **−2.7**
    (**up to 53 % fewer localization steps**)
  - *vs MetaGPT, same o3-mini*: Coverage 81.5 % vs 16.6 % → **+64.9**; Pass Rate 69.7 % vs 4.5 % →
    **+65.2**; Voting Rate 75.0 % vs 10.2 % → +64.8; LOC 23 977.3 vs 225.3 → +23 752 LOC
- **Cost:** indexing time n/s; **efficiency reported as a 30–50 % reduction in localization
  effort/steps**; token overhead n/s.
- The paper also notes the unstructured baseline "saturates at Iteration 10 (59.6 % coverage)"
  while the RPG agent reaches 87.2 % coverage by Iteration 30 — a **7× volume increase**.

---

## 67. LingmaAgent (`MaLingma2025`) — FSE Companion 2025

- **L8 / O10 / N14 / I2 / T2 / P3 / G3 / TC0 / M3.**
- **N14** — MCTS-guided repository exploration (600 search iterations, 300 s max search time).
- **Delta (Ablation = Yes, same GPT-4 Turbo backbone):**
  - Resolved Ratio SWE-bench Lite 21.33 % vs (w/o MCTS & summary) 16.00 % → **+5.33**;
    Apply Rate 85.67 % vs 83.33 % → +2.34
  - vs SWE-agent: Resolved Ratio 21.33 % vs 18.00 % → **+3.33 (18.5 % relative)**;
    Fault localization function-level 49.3 % vs 45.3 % → +4.0; file-level 67.7 % vs 61.0 % → **+6.7**
  - **Average cost $3.99 per issue vs SWE-agent $2.51 → +$1.48** ← **the proposed system is more
    expensive**
- **Cost:** indexing n/s; **latency 300 s maximum search time per issue** (self-imposed cap);
  token overhead n/s.

---

## 68. SWE-GPT (`MaSWEGPT2025`) — Proc. ACM Softw. Eng. (ISSTA) 2025

- **L13 / O4 / N16 / I6 / T2 / P3 / G3 / TC2 / M3.**
- **L13** — hybrid lexical-structural-execution.
- **N16** — hybrid rule-based, proactive and reactive navigation.
- **Delta (Ablation = Yes, process-centric-trained models vs their own foundation LLMs, same
  SWESynInfer workflow):**
  - SWE-bench Verified: 72B 30.20 % vs 25.40 % → **+4.80**;
    **7B 18.20 % vs 5.80 % → +12.40**;
    Chunk-Level Localization 51.16 vs 42.84 → +8.32; Function-Level 54.30 vs 45.66 → +8.64;
    File-Level 72.29 vs 61.34 → **+10.95**
  - SWE-bench Lite: 72B 22.00 % vs 18.00 % → +4.00; 7B 12.00 % vs 4.33 % → **+7.67**
  - Paper: 18.90 % relative over Qwen2.5-instruct 72B; 22.76 % relative over Llama-3.1-instruct 405B;
    the **7B model (18.20 %) outperforms Llama-3.1-instruct 70B (17.20 %)** on Verified and
    **12.00 % vs 7.00 %** on Lite.
- **Cost:** indexing n/s (hierarchical file system, "Repo Structure" tree generated at runtime);
  latency n/s; **$0.78 per issue** average cost for GPT-4o; open-source model API costs reported as
  "NULL (-)"; **maximum 1024 tokens generated per round**.

---

## 69. RepoSearcher (`MaDeepSearch2025`) — 2025

- **L6 / O4 / N4 / I6 / T2 / P3 / G1 / TC0 / M1.**
- **M1 — episodic only**: event-loop trajectory, no separate semantic index.
- **Delta (Ablation = Yes, same agent with off-the-shelf Qwen vs ToolTrain-trained models):**
  - *Function-level, 32B*: Recall@1 49.94 vs 32.38 → **+17.56**; Recall@3 +19.91;
    Recall@5 68.55 vs 48.19 → **+20.36**; MAP +20.42; MRR **+21.46**; nDCG@5 +21.14
  - *File-level, 32B*: Recall@1 68.03 vs 58.79 → +9.24; Recall@5 +7.56; MAP +9.43; MRR +9.14
  - *Function-level, 7B*: **Recall@5 62.38 vs 25.82 → +36.56**; MAP 53.28 vs 21.60 → **+31.68**
  - The paper notes that **with the original Qwen models RepoSearcher *underperformed* other agent
    frameworks** because of its simpler agent design, and only reached SOTA after ToolTrain.
- **Cost:** all fields n/s (SGLang used to accelerate sampling).

---

## 70. Code Summarization Beyond Function Level (`MakharevSumm2025`) — IEEE 2025

- **L8 / O1 / N1 / I1 / T7 / P1 / G1 / TC1 / M2.**
- **Delta (Ablation = Yes, deepseek-coder-1.3b, with vs without repository/class context):**
  - *Repository level, Modified CodeSearchNet, 2-shot*: BLEU4 9.70 vs 3.26 → **+6.44**;
    METEOR +8.84; ROUGEL +3.37; BLEURT +0.037;
    **BERTScoreF1 0.699 vs 0.706 → −0.007** ← **NEGATIVE**;
    **SIDE 0.277 vs 0.142 → +0.135 (lower is better ⇒ REGRESSION)** — the paper notes a "divergence
    from the stylistic conciseness of the ground truth"
  - *Class level, Modified ClassEval, 0-shot (skeleton vs function)*: SIDE **−0.043** (improvement);
    BLEURT +0.037; BERTScoreF1 +0.051; ROUGEL **+10.7**; METEOR **+11.3**; BLEU4 +6.67
- **Cost:** indexing n/s; latency n/s;
  **token overhead ~15 000 tokens (K=50 chunks) or ~3 600 tokens (K=12); the K=50 configuration is
  ≈ 93.75 % of the 16 K context window** — the system deliberately "fully utilizes" the window.

---
