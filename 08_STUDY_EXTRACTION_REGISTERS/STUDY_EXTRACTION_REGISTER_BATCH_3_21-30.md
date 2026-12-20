# STUDY EXTRACTION REGISTER — BATCH 3 (studies 21–30 of 130)

All values transcribed from the supplied extraction files. Parser-verified: 9/9 labels per file.

---

## BATCH-3 REGISTER TABLE

| # | Study | Bib key | L | O | N | I | T | P | G | TC | M | Ablation | Benchmark |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 21 | RRG (pref.-guided refactored tuning) | `GaoRAG2024` | L1 | O6 | N1 | I1 | T1 | P1 | G2 | TC1 | M2 | **Yes** | ConCode; CodeSearchNet (java, python) |
| 22 | PyCraft | `DilharaFusion2024` | L12 | O11 | N5 | I2 | T5 | P2 | G1 | TC0 | M3 | **No** | 20 CPATs; 200 top-tier projects; 44 PRs |
| 23 | CoCoMIC | `DingCoCoMIC2024` | L1 | O3 | N2 | I4 | T1 | P1 | G2 | TC0 | M2 | **Yes** | CodeXGLUE (CoNaLa) |
| 24 | CoCoHaNeRe (hard-neg. mining) | `Fan2025` | L1 | O1 | N1 | I3 | T4 | P1 | G1 | TC1 | M2 | **Yes** | CoSQA; Java dataset |
| 25 | GRACG | `Fedorov2025` | L6 | O9 | N1 | I1 | T1 | P1 | G1 | TC1 | M2 | **Yes** | EvoCodeBenchPlus |
| 26 | DepTrans (C-to-Rust) | `FengCtoRust2026` | L10 | O9 | N5 | I6 | T5 | P2 | G3 | TC1 | M2 | **Yes** | not stated in extraction |
| 27 | DEVLoRe | `FengBugLoc2025` | L5 | O4 | N5 | I1 | T2 | P4 | G3 | TC0 | M2 | **Yes** | Defects4J v1.2 & v2.0; SWE-bench Lite |
| 28 | **CodeBERT** | `Feng2020` | L1 | O1 | N1 | I3 | T7 | P1 | G1 | TC1 | M2 | **Yes** | CodeSearchNet; CodeNN |
| 29 | FixDeps | `FruntkeDeps2025` | L12 | O4 | N4 | I2 | T14 | P3 | G1 | TC2 | M1 | **Yes** | 65-project subset (light slice) |
| 30 | LiSSA | `Fuchss2025` | L1 | O1 | N1 | I1 | T9 | P1 | G1 | TC0 | M2 | **Yes** | SMOS; iTrust; requirements-to-code tasks |

---

## 21. RRG — Preference-Guided Refactored Tuning (`GaoRAG2024`) — ASE 2024

- **L1 / O6 / N1 / I1 / T1 / P1 / G2 / TC1 / M2.** Refactored (compressed) retrieval context.
- **Delta (Ablation = Yes, same-LLM, RRG vs RAG baseline, 5 Tier-1 backbones × 3 datasets — 45 cells):**
  - **GPT2-s**: ConCode EM +2.25, BLEU +1.24, CodeBLEU +1.66; CSN-java EM +0.40, BLEU +2.54,
    CodeBLEU +1.74; CSN-python EM +0.15, BLEU +2.09, CodeBLEU +1.98
  - **PolyCoder**: ConCode EM +3.61, BLEU +1.66, CodeBLEU +1.90; CSN-java EM +0.70, BLEU +0.97,
    CodeBLEU +0.24; **CSN-python EM +0.00**, BLEU +0.81, CodeBLEU +1.15
  - **CodeGEN**: ConCode EM +3.26, BLEU +2.03, CodeBLEU +1.52;
    **CSN-java EM −0.35, BLEU +0.27, CodeBLEU −0.33**;
    **CSN-python EM −0.06, BLEU +0.41, CodeBLEU +0.07**
  - **GPT2-m**: ConCode EM +3.31, BLEU +3.45, CodeBLEU +2.50;
    **CSN-java EM −0.20, BLEU +1.27, CodeBLEU +0.38**;
    **CSN-python EM −0.05, BLEU +0.53, CodeBLEU +0.82**
  - **CodeGPT**: ConCode EM +2.81, BLEU +2.55, CodeBLEU +2.30; CSN-java EM +0.90, BLEU +3.28,
    CodeBLEU +1.99; CSN-python EM +0.30, BLEU +2.38, CodeBLEU +1.90
  - Paper headline: *"increases of up to 28 % on EM, 13 % on BLEU, and 6.8 % on CodeBLEU"*.
- **Cost (token overhead reported):** ConCode **64 vs 126 tokens** raw; CodeSearchNet **168 vs 449–556
  tokens** raw; **12.5 % (ConCode) and 32.8 % (CodeSearchNet)** of the 512-token block size.
  Indexing/latency not specified.

---

## 22. PyCraft (`DilharaFusion2024`) — Proc. ACM Softw. Eng. 1(FSE) 2024

- **L12 / O11 / N5 / I2 / T5 / P2 / G1 / TC0 / M3.**
- **O11** — native version control history: CPATs mined from historical "version history".
- **N5** — hybrid deterministic (static analysis of mined patterns) + reactive (feedback iteration
  with the LLM).
- **TC0** — the paper *claims* PyCraft *"transcends software evolution"* but describes **no**
  synchronisation mechanism for its index; pattern discovery is a discrete step on history.
- **M3** — semantic (mined CPATs + inferred transformation rules) + episodic (feedback iteration
  trajectory of successfully generated and validated variants).
- **P2** — reactive loop.
- **Delta (Ablation = No):** **no same-LLM ablation** — the baseline is PyEvolve, a purely
  static-analysis tool with no LLM. Absolute only:
  F-measure (correct variant identification) **96.6 %** on 20 representative CPATs;
  average transformation volume **14× (up to 39×)** vs PyEvolve on 200 top-tier projects;
  patch acceptance **83 % (72/86)** across 44 pull requests; input-example expansion **58×**.
- **Cost:** all four fields **not specified**.

---

## 23. CoCoMIC (`DingCoCoMIC2024`) — LREC-COLING 2024

- **L1 / O3 / N2 / I4 / T1 / P1 / G2 / TC0 / M2.**
- **I4** — joint attention layer fusion: the 128 `[SUM]` vectors are concatenated into the
  model's internal key–value states.
- **G2** — each retrieved entity (up to 128 tokens) distilled into **one** summary vector.
- **TC0** — Stage-1 indexing of the project context graph; the authors acknowledge the
  "under-development nature" of projects but describe no update strategy.
- **P1** — standard RAG framework.
- **Delta (Ablation = Yes, same CodeGen-350M-Mono backbone, vs "fine-tune" on in-file context):**
  Code Match EM 21.39 vs 15.97 → **+5.42** (relative **+33.94 %**);
  Code Match BLEU-4 41.65 vs 35.11 → **+6.54**;
  ID Match EM 31.26 vs 24.29 → **+6.97**;
  ID Match Prec. 55.45 vs 50.46 → +4.99; ID Match Rec. 57.83 vs 53.07 → +4.76;
  PPL 2.69 vs 2.87 → **−0.18** (lower is better).
- **Cost:** indexing time n/s; **training 400 GPU hours (8× A100, ~50 h per job)**;
  latency n/s; **token overhead 128 tokens ≈ 6.25 % of the 2 048-token window**, compressing up to
  **16 384 tokens (128×128)** of cross-file context.

---

## 24. CoCoHaNeRe — hard negative mining (`Fan2025`) — ACM TOSEM 2025

- **L1 / O1 / N1 / I3 / T4 / P1 / G1 / TC1 / M2.**
- **I3** — parametric fine-tuning: the repository knowledge is embedded into model weights, hence
  **no prompt token overhead at inference**.
- **TC1** — *"in production environments, we first employ the model to generate embeddings … which
  are then stored"*.
- **Delta (Ablation = Yes, same backbones RoBERTa / CodeBERT / GraphCodeBERT / UniXCoder, vs
  without hard-negative mining):**
  UniXCoder on Java: MRR 0.749 vs 0.688 → **+0.061 (+8.87 %)**; R@1 0.663 vs 0.582 → **+0.081
  (+13.92 %)**; R@5 0.854 vs 0.821 → +0.033; R@10 0.897 vs 0.875 → +0.022.
  CodeBERT on Java: MRR 0.732 vs 0.677 → **+0.055 (+8.12 %)**; R@1 0.642 vs 0.580 → **+0.062
  (+10.69 %)**.
- **Cost:** **indexing/training 1 h 56 m 30 s for k = 5** on the pre-training dataset (incl.
  memory-bank search/update overhead); latency n/s (search speed *"equivalent to that of other
  models"*); **token overhead: none** (parametric).

---

## 25. GRACG (`Fedorov2025`) — ASEW 2025

- **L6 / O9 / N1 / I1 / T1 / P1 / G1 / TC1 / M2.**
- **O9** — heterogeneous code graph (nodes FILE/CLASS/FUNCTION) + **precomputed GraphSAGE node
  embeddings**; retrieval is a learned query–node alignment over those embeddings.
- **TC1** — *"These embeddings are precomputed and serve as an efficient index … without re-running
  the GNN"*.
- **P1** — one-shot retrieval and generation.
- **Delta (Ablation = Yes, same backbones):**
  - Retrieval: GraphSAGE **Recall@5 close to 40 %** vs KNN — *"significantly outperforms KNN"*;
    **but MRR@5 slightly reduced** (the correct nodes are found but ranked lower).
  - Generation (EvoCodeBenchPlus, pass@1): DeepSeek 27.60 vs 26.65 → +0.95;
    StarCoder2 25.77 vs 24.81 → +0.96; CodeLlama 27.34 vs 27.07 → **+0.27**
    (all **under 1 %**).
- **Cost:** indexing/latency/token not specified; k = 5 snippets per prompt.

---

## 26. DepTrans — C-to-Rust translation (`FengCtoRust2026`) — FSE Companion 2026

- **L10 / O9 / N5 / I6 / T5 / P2 / G3 / TC1 / M2.**
- **G3** — *"large structural dependencies … are abstracted into concise docstrings, while smaller,
  pivotal code segments are provided verbatim"*.
- **TC1** — one-time indexing of the C call graph (Tree-Sitter) and the Rust-side dependency pool
  (ten syntactic types); no update mechanism as the source evolves.
- **P2** — reactive refinement loop (compiler feedback drives further iterations).
- **Delta (Ablation = Yes, two levels):**
  - Framework (DGIR vs File Context, Qwen2.5-Coder-32B): CSR 57.2 % vs 37.9 % → **+19.3**;
    CA 41.4 % vs 26.2 % → **+15.2**
  - Model (RAST-7B vs QWC-7B, both with DGIR): CSR 60.7 % vs 47.6 % → **+13.1**;
    CA 43.5 % vs 28.3 % → **+15.2**; CodeBLEU 65.4 vs 58.2 → +7.2
- **Cost:** indexing n/s; latency n/s; **token consumption exceeds 100k at the 5th iteration**;
  training on 4× A100.

---

## 27. DEVLoRe (`FengBugLoc2025`) — ACM TOSEM 2025

- **L5 / O4 / N5 / I1 / T2 / P4 / G3 / TC0 / M2.**
- **L5** — lexical (method bodies, class skeletons) + structural (signatures of invoked methods) +
  **diagnostic** (MethodRecorder runtime traces; DebugRecorder variable names/values at failure).
- **N5** — deterministic narrowing (MethodRecorder) then reactive targeted retrieval (DebugRecorder
  triggered by the LLM's method identification).
- **TC0** — no evolution mechanism described.
- **P4** — multi-stage sequential: localize methods → localize lines → generate patch.
- **Delta (Ablation = Yes, same LLM):**
  End-to-end fix rate (single-method) 28.0 % vs 4.7 % → **+23.3**;
  (non-single-method) 11.2 % vs 1.7 % → **+9.5**;
  Method localization accuracy (single) 49.3 % vs 27.8 % → **+21.5**;
  (non-single) 47.6 % vs 24.1 % → **+23.5**;
  Exact buggy-line match (single) 50.3 % vs 40.3 % → +10.0;
  Plausible patch rate with ground-truth localization (single) 43.1 % vs 9.4 % → **+33.7**.
- **Cost:** **MethodRecorder/DebugRecorder extraction ~5 s each**; **bug fix ~315 s including ~300 s
  patch evaluation**; **average cost $0.057/bug**.

---

## 28. CodeBERT (`Feng2020`) — EMNLP 2020  ⚠ **EC1/EC2 ISSUE — SEE C2 BELOW**

- **L1 / O1 / N1 / I3 / T7 / P1 / G1 / TC1 / M2.**
- **L1** — *"We regard a piece of code as a sequence of tokens"*; *"CodeBERT only takes original
  code as the input"*; ASTs are explicitly **not** used.
- **O1** — *"the representations of codes are calculated in advance"* → flat vector space.
- **I3** — **parametric fine-tuning**; the repository knowledge lives in the **125 M parameters**.
- **T7** — NL–PL code search + documentation generation. **Benchmarks:** CodeSearchNet, CodeNN.
- **Tier 1** (125 M parameters, RoBERTa-base architecture, pre-2022).
- **Delta (Ablation = Yes, vs RoBERTa-base, same 125 M architecture):**
  MRR 0.7603 vs 0.6972 → **+0.0631**; Smoothed BLEU-4 overall 17.83 vs 16.57 → +1.26;
  C# summarization 22.36 vs 19.81 → +2.55;
  PL probing 85.66 vs 62.45 → **+23.21**; NL probing 74.53 vs 61.21 → **+13.32**.
- **Cost:** **training 600 min (MLM) + 120 min (RTD) per 1 000 batches on a DGX-2 with 16 V100**;
  indexing/latency/token not specified.
- **G1** — individual functions with paired documentation. **TC1** — precomputed embeddings.

---

## 29. FixDeps (`FruntkeDeps2025`) — Proc. ACM Softw. Eng. 2(FSE) 2025

- **L12 / O4 / N4 / I2 / T14 / P3 / G1 / TC2 / M1.**
- **M1 — episodic only**: LangGraph/event-loop trajectory, **no separate semantic index**.
- **TC2** — `compile_maven_stateful` persists applied diffs across invocations.
- **P3** — agentic feedback loop.
- **Delta (Ablation = Yes, Agentic vs Zero-Shot, n = 65):**
  - Fixed (test-suite success) **Sonnet 3.5: 12 vs 12 → delta = 0** ← **NO IMPROVEMENT**
  - Fixed **GPT-4o: 9 vs 8 → +1**; **GPT-4o mini: 6 vs 4 → +2**
  - Fixed **Gemini Pro: 4 vs 10 → −6** ← **NEGATIVE**
  - Test errors (compilation success) **Sonnet 3.5: 10 vs 28 → −18**
  - **Total runtime Sonnet 3.5: 4.2 h vs 12.6 h → −8.4 h**
  - **Avg. cost/try: $0.85 vs $1.98 → −$1.13**
  - Zero-shot hyperparameter optimization (Haiku 3, Trial 8 vs baseline):
    **Test success 5 vs 7 → −2** ← **NEGATIVE**;
    Test error 19 vs 22 → −3;
    **Input tokens 10.2 M vs 32.4 M → −22.2 M**;
    **Duration 5.3 h vs 13.1 h → −7.8 h**
- **Cost:** indexing n/s; latency n/s per query (total runtimes given);
  **≈ 500 000 input tokens per project (cumulative) for the Zero-Shot baseline**.

---

## 30. LiSSA (`Fuchss2025`) — ICSE 2025

- **L1 / O1 / N1 / I1 / T9 / P1 / G1 / TC0 / M2.**
- **T9** — issue–commit linking and software traceability recovery.
- **TC0** — evaluated on fixed benchmarks (SMOS, iTrust); no evolution mechanism.
- **Delta (Ablation = Yes, same GPT-4o, two internal ablations):**
  - **Prompting**: CoT (Prompt 2) vs KISS (Prompt 1) — Avg F1 0.322 vs 0.312 → **+0.010**;
    **Avg F2 0.368 vs 0.369 → −0.001** ← **NEGATIVE/neutral**
  - **Representation (RQ3)**: fine-grained sub-artifact (Sentence/Method) vs artifact-level
    ("None") — Avg F1 0.257 vs 0.322 → **−0.065** ← **NEGATIVE**;
    Avg F2 0.297 vs 0.368 → **−0.071** ← **NEGATIVE**
    Authors' conclusion: *"on average, the additional preprocessing is not beneficial for this task."*
- **Cost:** indexing n/s; latency n/s; token n/s;
  **total evaluation cost ≈ $850 (GPT-4o) vs ≈ $30 (GPT-4o mini) for comparable results**.

---
