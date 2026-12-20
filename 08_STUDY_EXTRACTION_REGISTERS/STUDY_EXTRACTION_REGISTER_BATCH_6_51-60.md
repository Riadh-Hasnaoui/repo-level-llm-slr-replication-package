# STUDY EXTRACTION REGISTER — BATCH 6 (studies 51–60 of 130)

All values transcribed from the supplied extraction files. Parser-verified: 9/9 labels per file.



---

## BATCH-6 REGISTER TABLE

| # | Study | Bib key | L | O | N | I | T | P | G | TC | M | Ablation | Benchmark |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 51 | A³-CodGen | `LiaoA3CodGen2024` | L7 | O1 | N7 | I1 | T1 | P1 | G2 | TC1 | M2 | **Yes** | 29 repositories; 13 784 functions |
| 52 | HyRACC | `LiHyRACC2025` | L1 | O2 | N7 | I5 | T1 | **P4** | G3 | TC0 | M2 | **Yes** | Java Android API completion; Python DL line completion |
| 53 | SWE-Debate | `LiSWEDebate2025` | L12 | O5 | N16 | I10 | T2 | P3 | G1 | TC2 | M3 | **Yes** | SWE-bench Verified; SWE-bench Lite |
| 54 | COLA | `LiCOLA2025` | L2 | O5 | N2 | I1 | T1 | P1 | G1 | TC0 | M2 | **Yes** | COLA-132K |
| 55 | MGS3 | `LiMGS32025` | L1 | O1 | N1 | I3 | T7 | P1 | G3 | TC0 | M2 | **Yes** | CSN; Adv; CoSQA; XLCoST-FL/BL; SO-DS; StaQC; CoNaLa |
| 56 | CONAN | `LiCodingAssistant2025` | L7 | O1 | N1 | I7 | T10 | P1 | G1 | TC0 | M2 | **Yes** | CodeSearchNet (1.2M Python + 1.6M Java functions) |
| 57 | IDECoder | `LiIDE2024` | L13 | O7 | N5 | I13 | T1 | P2 | G2 | **TC3** | M3 | **Yes** | not stated in extraction |
| 58 | Kept | `LiYueBugLoc2025` | L6 | O3 | N2 | I8 | T13 | P1 | G1 | TC1 | M2 | **Yes** | commit-level bug localization |
| 59 | CodeBridge | `LiangZeroShot2025` | L7 | O1 | N9 | I1 | T7 | P1 | G3 | TC1 | M2 | **Yes** | SQL; Solidity; CoSQA |
| 60 | RepoGenix | `LiangRepoGenix2024` | L6 | O5 | N2 | I1 | T1 | P1 | G1 | TC0 | M2 | **Yes** | CrossCodeEval (Python subset) |

---

## 51. A³-CodGen (`LiaoA3CodGen2024`) — IEEE TSE 2024

- **L7 / O1 / N7 / I1 / T1 / P1 / G2 / TC1 / M2.**
- **L7** — dual-view lexical-distilled: raw AST-derived code + LLM-generated function summaries
  (GPT-3.5-Turbo), stored as separate **code vectors** and **summary vectors**.
- **TC1** — "Repository Knowledge Base Construction" phase with `ada-embedding-002`.
- **Delta (Ablation = Yes, full framework vs Vanilla GPT-3.5-Turbo-16k):**
  - 3rd-Party Library Reuse Awareness F1 0.720 vs 0.635 → **+0.085**
  - **3rd-Party Library Reuse Correctness F1 0.852 vs 0.644 → +0.208**
  - **Library Coverage 0.940 vs 0.786 → +0.154**
  - **Avg LOC 12.804 vs 16.308 → −3.504 (lower is better)** — the system generates more concise code
  - Local Reuse Awareness F1 0.694 vs **N/A**; Global Reuse Awareness F1 0.606 vs **N/A**
    (the baseline has no mechanism to supply the required repository context)
- **Cost:** indexing n/s (13 784 functions across 29 repositories, no duration); latency n/s;
  token overhead n/s (16 k context window).

---

## 52. HyRACC (`LiHyRACC2025`) — IEEE 2025

- **L1 / O2 / N7 / I5 / T1 / P4 / G3 / TC0 / M2.**
- **O2** — hybrid databases at **both block-level and token-level**; two-step retrieval scheme.
- **I5** — iterative logit recalibration (linear interpolation of probability distributions).
- **TC0** — future work explicitly proposes a *"memory replacement mechanism to address the issue
  of frequent construction of token-level databases"*.
- **Delta (Ablation = Yes, base model vs base + HyRACC):**
  - Java Android API completion: CodeGPT ES 56.21 vs 43.43 → **+12.78**; EM 21.40 vs 4.93 → **+16.47**;
    UnixCoder ES 58.78 vs 48.84 → **+9.94**; EM 24.10 vs 3.17 → **+20.93**
  - Python DL line completion: **StarCoder-1B ES 52.25 vs 51.60 → +0.65**;
    **EM 22.24 vs 21.26 → +0.98** ← very small effect on this task
  - Abstract: average improvement of **11.5 % in EM and 18.7 % in ES** on small LMs.
- **Cost:** indexing n/s; **latency reported as generation speed: 158.60 tokens/s (CodeGPT),
  168.72 tokens/s (UnixCoder), 84.30 tokens/s (StarCoder-1B)**, within the 200 ms expectation for
  developer tools; **token overhead: none** (logit-based integration, not prompt concatenation).

---

## 53. SWE-Debate (`LiSWEDebate2025`) — 2025

- **L12 / O5 / N16 / I10 / T2 / P3 / G1 / TC2 / M3.**
- **N16** — hybrid rule-based (static dependency graph), proactive (graph-guided chain generation)
  and reactive navigation.
- **I10** — persistent graph-based plan state.
- **TC2** — MCTS state updated after edits/tests.
- **Delta (Ablation = Yes, identical backbone DeepSeek-V3-0324):**
  - Pass@1 SWE-bench-Verified 41.4 % vs SWE-Agent 38.8 % → **+2.6**; vs SWE-Search 35.4 % → **+6.0**
  - **Acc@1 File (SWE-bench-Lite) 81.67 % vs SWE-Agent 67.00 % → +14.67**
  - Component ablations: **w/o Multiple Chain Generation 31.4 % → +10.0** (largest contributor);
    w/o Edit Plan 35.4 % → +6.0; **w/o Multi-Agent Debate 37.2 % → +4.2**
- **Cost:** all four fields n/s; the authors note graph construction is "computationally expensive"
  and that "batch processing … limits integration with real-time development".

---

## 54. COLA (`LiCOLA2025`) — ASE 2025

- **L2 / O5 / N2 / I1 / T1 / P1 / G1 / TC0 / M2.**
- **L2** — structural/semantic only (the only pure-L2 study ingested so far).
- **TC0** — evolution explicitly out of scope.
- **Delta (Ablation = Yes, aiXcoder-7B-v2 vs aiXcoder-7B, COLA-132K):**
  EM API Python 69.7 vs 62.5 → **+7.2**; BLEU +5.3;
  EM API Java 78.5 vs 73.3 → +5.2; BLEU **+0.9**;
  EM API C++ 64.1 vs 56.0 → **+8.1**; BLEU **+1.4**;
  EM API Go 68.2 vs 62.3 → +5.9; BLEU (truncated in extraction).
  Paper reports a relative EM improvement of **19.7 % for Python code spans**.
- **Cost:** indexing n/s;
  **training 20 h SFT + 31 h DPO on 8 A100 GPUs**;
  **token overhead substantial: average 12 000 tokens of retrieved cross-file context per inference
  call** (128 k context window).

---

## 55. MGS3 (`LiMGS32025`) — KDD 2025

- **L1 / O1 / N1 / I3 / T7 / P1 / G3 / TC0 / M2.**
- **G3** — statement-level, block-level and function-level retrieval granularity.
- **I3** — parametric fine-tuning; no inference-time token overhead.
- **Delta (Ablation = Yes, CodeBERT baseline vs CodeBERT + MGS3, fine-tuned, MRR):**
  CSN 71.4 vs 69.3 → **+2.1**; Adv 29.4 vs 27.2 → +2.2; CoSQA 66.0 vs 64.7 → +1.3;
  XLCoST-FL 60.7 vs 58.0 → +2.7; SO-DS 27.3 vs 23.1 → **+4.2**; StaQC 27.6 vs 23.4 → **+4.2**;
  **XLCoST-BL 38.9 vs 30.9 → +8.0**; CoNaLa 25.0 vs 20.9 → **+4.1**.
  Same base models also include GraphCodeBERT, UniXCoder, CodeT5+.
- **Cost:** indexing n/s (offline phase, no duration; 4× Intel Xeon Gold 5218 + 2× Tesla A100);
  **latency: "does not increase the online latency"** (representations pre-constructed offline),
  no absolute values; token overhead n/s at inference (parametric);
  **granularity payload sizes: 122.2 tokens (function), 51.3 (block), 15.7 (statement)**.

---

## 56. CONAN (`LiCodingAssistant2025`) — ACM TOIS 2025

- **L7 / O1 / N1 / I7 / T10 / P1 / G1 / TC0 / M2.**
- **L7** — dual-view: raw code documents + LLM-generated "gists".
- **I7** — hybrid in-context & attention-fusion (Fusion-in-Decoder architecture).
- **T10** — unified retrieval-augmented multi-task coding assistance.
- **Delta (Ablation = Yes, CONAN vs "w/o RAG" = CodeT5-base, same backbone):**
  - CgCSN-P: BLEU 32.9 vs 6.3 → **+26.6**; CBLEU 37.3 vs 14.8 → **+22.5**
  - CgCSN-J: BLEU 37.7 vs 12.2 → **+25.5**; CBLEU 45.4 vs 17.8 → **+27.6**
  - Concode: BLEU 42.8 vs 39.6 → **+3.2**; CBLEU 45.1 vs 43.8 → **+1.3**
  - CsCSN-P: BLEU 23.5 vs 20.4 → **+3.1**; CsCSN-J: BLEU 26.5 vs 20.5 → **+6.0**
  - PY150: EM 40.1 vs 36.0 → **+4.1**; ES 69.4 vs 66.8 → +2.6
  - JavaCorpus: EM 26.0 vs 25.2 → **+0.8**; ES 62.9 vs 58.0 → **+4.9**
- **Cost:** indexing n/s;
  **index size: database contains 1.2 M Python functions and 1.6 M Java functions** (storage not given);
  latency n/s; token overhead n/s (top-5 retrieved documents).

---

## 57. IDECoder (`LiIDE2024`) — LLM4Code 2024

- **L13 / O7 / N5 / I13 / T1 / P2 / G2 / TC3 / M3.**
- **L13** — hybrid lexical-structural-execution (IDE static context + diagnostics).
- **O7** — LSP-indexed workspace.
- **I13** — sequential CoT-injection & iterative refinement.
- **TC3 (Continuous)** — *"IDEs can manage the entire project structure and provide practical
  cross-file context information"* → the IDE keeps the context synchronised.
- **Delta (Ablation = Yes, same GPT-3.5-Turbo backbone, IDECoder vs Basic RAG):**
  **EM 10.46 % vs 9.77 % → +0.69**; CodeBLEU 34.16 % vs 31.65 % → **+2.51**;
  Syntax Match 50.73 % vs 48.92 % → **+1.81**.
  Against the **In-file** baseline the deltas are larger: **EM +3.09, CB +6.32, SM +6.56**.
- **Cost:** all four fields n/s; the authors stress the system is "practical", "real-time" and
  "lightweight", and that docstrings/signatures "largely reduce the context length" — but give no
  quantitative values.

---

## 58. Kept (`LiYueBugLoc2025`) — Proc. ACM Softw. Eng. 2(FSE) 2025

- **L6 / O3 / N2 / I8 / T13 / P1 / G1 / TC1 / M2.**
- **O3** — relational code graph (TextKG + CodeKG).
- **I8** — hybrid in-context, parametric and attention-fusion integration.
- **Delta (Ablation = Yes, Kept/UniXcoder with TextKG+CodeKG vs NoKG, commit-level, Table 4):**
  **MRR 0.461 vs 0.428 → +0.033**; MAP 0.267 vs 0.256 → +0.011; Top@1 0.362 vs 0.331 → **+0.031**;
  Top@3 0.507 vs 0.475 → +0.032; Top@5 0.567 vs 0.537 → +0.030.
  Paper's summary: average improvement of **6.70 %, 6.24 %, 9.37 %, 4.93 %, 4.44 %** across
  MRR, MAP, Top@1, Top@3, Top@5.
- **Cost:** indexing n/s; **fine-tuning 355 minutes on 2× NVIDIA A100 — a 22 % increase over the
  291 minutes of the model without knowledge injection** (a rare, explicit cost-of-knowledge
  statement);
  **index content: 403 118 code entities and 862 473 code relationships**; latency n/s; token n/s.

---

## 59. CodeBridge (`LiangZeroShot2025`) — Proc. ACM Softw. Eng. 2(FSE) 2025

- **L7 / O1 / N9 / I1 / T7 / P1 / G3 / TC1 / M2.**
- **N9** — fused retrieval (lexical + distilled + synthetic views fused).
- **TC1** — offline codebase processing is a "one-time effort".
- **Delta (Ablation = Yes, CodeBridge vs CoCoSoDa baseline):**
  **MRR avg 0.671 vs 0.554 → +21.4 %**; **Top-1 avg 0.573 vs 0.443 → +30.6 %**;
  MRR SQL 0.811 vs 0.555 → **+0.256**; Solidity 0.658 vs 0.625 → **+0.033**;
  CoSQA 0.544 vs 0.482 → +0.062;
  Top-1 SQL 0.723 vs 0.441 → **+0.282**; Solidity 0.571 vs 0.541 → **+0.030**;
  CoSQA 0.424 vs 0.346 → +0.078.
  Abstract: outperforms UniXcoder by an average of **24.9 % in MRR**.
- **Cost:** indexing n/s;
  **latency 42.0 ms per sample** (LLM inference 36.0 ms, embedding 3.2 ms, retrieval 2.8 ms;
  batch size 64);
  token overhead n/s; **avoids the 129.0-minute training phase required by the competing
  fine-tuning-based approach (RAPID)**.

---

## 60. RepoGenix (`LiangRepoGenix2024`) — ASE 2024

- **L6 / O5 / N2 / I1 / T1 / P1 / G1 / TC0 / M2.**
- **Dual context**: analogous context (similar code chunks) + relevant context (import-related
  entities).
- **Delta (Ablation = Yes, same StarCoder-7B, dual vs single-context):**
  ES 80.82 vs Analogous 78.65 → **+2.17**; vs Relevant 78.69 → **+2.13**;
  ID-F1 77.31 vs Analogous 74.19 → **+3.12**; vs Relevant 74.85 → **+2.46**.
- **Cost (an explicit accuracy–cost trade-off):**
  **48.41 % reduction in inference time** with Context-Aware Selection (1024-token prompt) vs full
  4096-token context, with only a minor accuracy decrease;
  **token overhead 1024 or 2048 tokens per call** depending on CAS configuration.
  Indexing costs not detailed.

---
