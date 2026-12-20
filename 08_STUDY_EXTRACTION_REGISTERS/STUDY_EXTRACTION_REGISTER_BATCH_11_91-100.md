# STUDY EXTRACTION REGISTER — BATCH 11 (studies 91–100 of 130)

All values transcribed from the supplied extraction files. Parser-verified: 9/9 labels per file.

---

## BATCH-11 REGISTER TABLE

| # | Study | Bib key | L | O | N | I | T | P | G | TC | M | Ablation | Benchmark |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 91 | ToolGen | `WangAutoComplete2025` | L8 | O4 | N3 | I6 | T1 | P2 | G1 | TC1 | M3 | **Yes** | CoderEval (176 functions) |
| 92 | CODEMEM | `WangCodeMEM2026` | L10 | O6 | N5 | I12 | T21 | P3 | G3 | TC2 | M3 | **Yes** | CodeIF-Bench; CoderEval |
| 93 | CodeReviser | `WangDivideConquer2025` | L6 | O5 | N5 | I11 | T27 | **P4** | G3 | TC2 | M3 | **Yes** | Gerrit; Tufano-2022 |
| 94 | RAP-Gen | `WangRAPGen2023` | L11 | O6 | N1 | I11 | T14 | P1 | G1 | TC1 | M2 | **Yes** | TFix; Code Refinement; Defects4J |
| 95 | NEMOTRON-CORTEXA | `Sohrabizadeh2025` | L2 | O5 | N4 | I2 | T2 | P3 | G3 | TC1 | M3 | **Yes** | SWE-bench Lite / Verified |
| 96 | ProCC (multi-retrieval RAG) | `TanMultiRAG2025` | L7 | O1 | N10 | I1 | T1 | P1 | G1 | TC1 | M2 | **Yes** | CCEval; HumanEval; ProCC; Kuaishou |
| 97 | CGM | `TaoCGM2025` | L6 | O9 | N13 | I8 | T2 | **P4** | G3 | TC2 | M2 | **Yes** | SWE-bench Lite; ComplexCodeEval; CrossCodeEval |
| 98 | EnAgent | `TianEnsemble2026` | L12 | O4 | N4 | I2 | T2 | P3 | G1 | TC2 | M1 | **Yes** | SWE-bench Verified |
| 99 | TRACE | `TuTrace2025` | L6 | O3 | N4 | I1 | T18 | P3 | G3 | TC1 | M2 | **Yes** | test repair benchmark |
| 100 | RAG vs fine-tuning (in industry) | `WangRAGvsFT2025` | L6 | O6 | N11 | I6 | T1 | P1 | G1 | TC0 | M2 | **Yes** | 120 000 files, industry |

---

## 91. ToolGen (`WangAutoComplete2025`) — ACM TOSEM 2025

- **L8 / O4 / N3 / I6 / T1 / P2 / G1 / TC1 / M3.**
- **N3** — reactive: the emitted `<COMP>` marker triggers an autocompletion tool.
- **Delta (Ablation = Yes, same architecture and fine-tuning data, with vs without `<COMP>` tokens):**
  - **CodeLlama-7b**: BLEU-4 0.425 vs 0.408 → **+4.2**; EM 6.9 % vs 5.7 % → **+21.1**;
    **CodeBLEU 0.358 vs 0.360 → −0.6 %** ← **NEGATIVE**;
    **Edit Similarity 66.3 % vs 67.9 % → −2.4 %** ← **NEGATIVE**;
    **Dependency Coverage 18.4 % vs 14.0 % → +31.4**;
    **Static Validity Rate 72.0 % vs 49.7 % → +44.9**;
    **Test Pass Rate 8.5 % (15/176) vs 6.8 % (12/176) → +25.0**
  - **CodeT5-220M**: BLEU-4 +6.2; EM +27.9; DepCov +36.4; ValRate +49.3; Pass@1 +40.0
  - **CodeGPT-124M**: BLEU-4 +2.7; EM +11.9; DepCov +39.1; ValRate +57.7;
    **Pass@1 3.4 % (6/176) vs 3.4 % (6/176) → delta = 0 %** ← **NULL**
- **Cost:** indexing n/s; **latency 0.64 s (GPT), 0.87 s (T5), 2.36 s (Llama) per function**;
  **token overhead: average 5.54 `<COMP>` markers per function in training, 5.02–7.05 predicted**.

---

## 92. CODEMEM (`WangCodeMEM2026`) — 2026

- **L10 / O6 / N5 / I12 / T21 / P3 / G3 / TC2 / M3.**
- **T21** — repository-level iterative code generation.
- **Delta (Ablation = Yes, all with DeepSeek-V3.2, vs Full-Context BM25):**
  Instruction Accuracy 46.1 vs 41.1 → **+5.0**; Conversation Accuracy 42.8 vs 38.4 → **+4.4**;
  Pass@1 (CoderEval Turn-5) 55.7 vs 50.9 → **+4.8**;
  **Instruction Forgetting Ratio reduced from ≈35 % to ≈15 % at turn 9**.
  Relative improvements reported: **12.2 % IA, 11.5 % CA**, and **2–3 fewer interaction rounds**.
- **Cost:** indexing n/s;
  **latency 54.1 s per round (CodeIF-Bench), 34.2 s per round (CoderEval)**;
  **token overhead 107.8 K per session (CodeIF-Bench), 52.6 K (CoderEval)** — the AST-filtered
  key–value representation saves ≈30 K tokens per session versus standard multi-turn dialogue.

---

## 93. CodeReviser (`WangDivideConquer2025`) — ACM TOSEM 2025

- **L6 / O5 / N5 / I11 / T27 / P4 / G3 / TC2 / M3.**
- **T27** — automated code revision.
- **Delta (Ablation = Yes, same CodeT5-base backbone):**
  - *Gerrit, CRB*: EM 19.3 % vs 8.7 % → **+10.6**; CodeBLEU +0.5; EP +3.8; **LA +14.2**; RA +2.4
  - *Gerrit, CRA*: EM 40.8 % vs 30.2 % → **+10.6**; CodeBLEU +2.8; EP +4.6; LA +6.8; **RA +11.8**
  - *Tufano-2022, CRB*: EM 7.6 % vs 4.7 % → **+2.9**; CodeBLEU +0.3; EP +5.2; LA +4.6; **RA +0.3**
  - *Tufano-2022, CRA*: EM 20.5 % vs 15.9 % → **+4.6**; CodeBLEU +0.5; EP +6.0; LA +5.5; RA +3.6
  - Paper: on Gerrit, *"exceeding the best-performing baseline (CCT5 with 13.5 %) by around 43 %"*.
- **Cost:** indexing n/s; latency n/s; token overhead n/s (formally 2 × k tokens, k = identified
  spans); hardware 4× RTX 4090.

---

## 94. RAP-Gen (`WangRAPGen2023`) — ESEC/FSE 2023

- **L11 / O6 / N1 / I11 / T14 / P1 / G1 / TC1 / M2.**
- **L11** — hybrid lexical-diagnostic (code + bug-fix pairs retrieved from history).
- **Delta (Ablation = Yes, vs CodeT5-base without retrieval):**
  - **TFix (deduplicated)**: EM 54.15 % vs 53.46 % → **+0.69**; BLEU-4 +0.74 ← **near-null**
  - **Code Refinement (Small)**: EM 24.80 % vs 21.61 % → **+3.19**; BLEU-4 +0.85
  - **Code Refinement (Medium)**: EM 15.84 % vs 13.96 % → +1.88; BLEU-4 +2.37
  - **Defects4J (perfect FL)**: correct patches v1.2 72 vs 58 → **+14**; v2.0 53 vs 28 → **+25**
  - **Defects4J (spectrum-based FL)**: v1.2 48 vs 27 → **+21**; v2.0 26 vs 13 → **+13**
  - Fix-operation error-line-removal precision 97.09 % vs 96.52 % → +0.57
- **Cost:** **indexing 5–9 h** (DPR training/encoding, NVIDIA A100-40G) and **< 1 h** (BM25 on
  CPU); latency n/s (a 5-hour timeout is mentioned for Defects4J); token overhead n/s.

> **The TFix result is a fourth independent instance of the metric-direction pattern.** Retrieval
> adds almost nothing on the completion task (EM +0.69) while adding a great deal on repair
> (correct patches +14 to +25). Consistent with CosFL, CatCoder and MANIPLE.

---

## 95. NEMOTRON-CORTEXA (`Sohrabizadeh2025`) — ICML 2025

- **L2 / O5 / N4 / I2 / T2 / P3 / G3 / TC1 / M3.**
- **Delta (Ablation = Yes, same Claude 3.5 Sonnet, varying the provided context):**
  Pass@1 52.6 % vs 44.6 % → **+8.0**; Pass@9 61.4 % vs 51.4 % → **+10.0**;
  **Recall@k (file retrieval) 70.33 % vs 55.67 % → +14.66** (NV-EmbedCode vs NV-EmbedQA-v2);
  **Recall (entity localization) 67.62 % vs 57.03 % → +10.59** (model ensemble vs temperature
  sampling).
- **Cost:** indexing n/s; latency n/s;
  **token overhead ≈ 454 370 input tokens per unique issue-resolution instance**;
  across 707 unique SWE-bench instances: **321.24 M input tokens, 10.65 M output tokens**.

---

## 96. ProCC — multi-retrieval RAG (`TanMultiRAG2025`) — ACM TOSEM 2025

- **L7 / O1 / N10 / I1 / T1 / P1 / G1 / TC1 / M2.**
- **N10** — adaptive retrieval selection (multi-retriever fusion and selection).
- **Delta (Ablation = Yes, DeepSeek-Coder-6.7B):**
  CCEval-Java Code Match EM 23.05 % vs 11.22 % → **+11.83**; ES +3.43; ID-EM +13.61; ID-F1 +6.44;
  CCEval-TypeScript EM +7.72; CCEval-C# EM +12.33;
  HumanEval-Infilling EM 76.30 % vs 71.52 % → +4.78; ES +3.27;
  ProCC-Infilling EM +4.76; ES +1.62;
  **Kuaishou Private-Domain (industry) EM 54.82 % vs 43.90 % → +10.92**; ES +4.52;
  **Plug-and-play augmentation of fine-tuned models: averaged EM +6.5 %**.
- **Cost:** indexing n/s; **latency 0.080 s retrieval per query** (vs FT2Ra 0.413 s, GraphCoder
  0.528 s — the paper's own comparison); operates on a single A100; token overhead n/s.

> **Industrial-proprietary evaluation:** this study evaluates on the Kuaishou
> private-domain benchmark, i.e. an industrial proprietary code corpus.

---

## 97. CGM (`TaoCGM2025`) — NeurIPS 2025

- **L6 / O9 / N13 / I8 / T2 / P4 / G3 / TC2 / M2.**
- **O9** — integrated hybrid graph-vector-lexical index; **512:1 node-token compression ratio**.
- **Delta (Ablation = Yes):**
  - SWE-bench Lite, Qwen2.5-72B: Resolve Rate 43.00 % vs (w/o R3) 9.67 % → **+33.33**;
    vs (w/o CGM Reader / FlatGraph) 5.33 % → **+37.67**
  - ComplexCodeEval Java, Qwen2.5-72B: EM 47.00 % vs standalone 26.00 % → **+21.00**;
    ES 78.86 % vs 54.14 % → **+24.72**
  - ComplexCodeEval Python: EM 43.00 % vs 28.00 % → +15.00; ES 72.60 % vs 57.12 % → +15.48
  - CrossCodeEval Java, Qwen2.5-Coder-7B: EM 51.61 % vs (w/o Graph Mask) 48.71 % → **+2.90**;
    ES 84.62 % vs 83.40 % → +1.22
- **Cost:** **indexing ≥ 3 minutes per repository** depending on complexity;
  **latency 3–7 s per issue (retriever), 3.934–8.553 s per query (reader, 1k–8k tokens)**;
  token overhead n/s (512:1 compression stated).

---

## 98. EnAgent (`TianEnsemble2026`) — ICSE 2026

- **L12 / O4 / N4 / I2 / T2 / P3 / G1 / TC2 / M1.**
- **M1 — episodic only**: no offline index; interacts directly with the file system.
- **Delta (Ablation = Yes, identical candidate pools, vs "Average" = random selection of one
  patch from N candidates, i.e. the no-pruning/no-selection condition):**
  Gemini 2.5 Pro 62.27 % vs 53.40 % → **+8.87**; Claude 3.7 Sonnet 66.40 % vs 61.33 % → +5.07;
  GPT-4.1 59.00 % vs 51.40 % → +7.60; **Mixture 65.67 % vs 56.33 % → +9.34**.
- **Cost:** indexing n/s (no offline indexing);
  **latency 22.01–23.27 s per issue**;
  **token overhead 22K–27K per issue — pruning 3.08K tokens, selection 22.07K (> 85 % of the
  overhead)**.

---

## 99. TRACE (`TuTrace2025`) — APSEC 2025

- **L6 / O3 / N4 / I1 / T18 / P3 / G3 / TC1 / M2.**
- **T18** — automated test repair.
- **Delta (Ablation = Yes, same backbones GPT-4 / DeepSeek-Coder, vs NaiveLLM which sees
  only the focal method change and the test code, no repository context):**
  - SPR (%): 100 vs 100 → **0** — **NULL at ceiling**
  - CPR (%): 97.1 vs 88.7 → **+8.4 pp**
  - CodeBLEU: 84.97 vs 83.67 → **+1.30**
  - Accuracy (%): 38.24 vs 30.88 → **+7.36 pp**
  - Consistency (%): 80.88 vs 69.85 → **+11.03 pp**
  - Quote: *"TRACE achieves 97.1% [CPR], closely matching SYNTER (96.2%) and outperforming
    REACCEPT (90.3%) and NaiveLLM (88.7%)"* — Sec. V.B / VI.A.
- **Cost:** indexing time/compute/size **not specified**; latency **not specified**;
  token overhead **not specified** (Table II reports a 38.67 % context "noise" ratio but
  no total token count).
- **Source of this update:** `uploads/Tu, Jingxiang, et al« Trace_ Test Repair via
  Agent-based Context Extraction with LLMs ».md` (Parts A–D). Same-backbone comparison,
  so the extraction is admissible as a controlled delta; the SPR null is a documented
  null result.

---

## 100. RAG or fine-tuning — in industry (`WangRAGvsFT2025`) — FSE Companion 2025

- **L6 / O6 / N11 / I6 / T1 / P1 / G1 / TC0 / M2.**
- **Delta (Ablation = Yes, vs Base LLM):**
  - **RAG_Sim-BM25 (top representation)**: EM 53.76 % vs 24.79 % → **+28.97**;
    ES 74.42 % vs 60.54 % → **+13.88**; BLEU 65.57 % vs 41.24 % → **+24.33**
  - **Hybrid FT+RAG_Sim-BM25**: EM 57.43 % vs 24.79 % → **+32.64**; ES 76.90 % vs 60.54 % →
    **+16.36**; BLEU 69.78 % vs 41.24 % → **+28.54**
- **Cost (the most complete cost comparison in the corpus):**
  **indexing 2 min (BM25) vs 19–37 min (neural) on 120 000 files**; embedding phase 34–74 min on
  a single A100;
  **latency 10.8 ms (BM25) vs 46.8–116 ms (neural) per completion query**;
  **token overhead ≈ 500 tokens per retrieved snippet, ≈ 2 254 for Top-5**;
  **fine-tuning bottleneck up to 41.4 h on 8× A100**;
  **the 5-snippet context causes an 87 % drop in token throughput (4 031 → 874 tokens/s)**.

---
