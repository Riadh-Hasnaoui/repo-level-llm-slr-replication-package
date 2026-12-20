# STUDY EXTRACTION REGISTER — BATCH 5 (studies 41–50 of 130)

All values transcribed from the supplied extraction files. Parser-verified: 9/9 labels per file.

---

## BATCH-5 REGISTER TABLE

| # | Study | Bib key | L | O | N | I | T | P | G | TC | M | Ablation | Benchmark |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 41 | Hostnik & Robnik-Šikonja | `Hostnik2025` | L1 | O1 | N1 | I7 | T1 | P1 | G1 | TC1 | M2 | **Yes** | RepoEval |
| 42 | InlineCoder | `HuInline2026` | L6 | O2 | N7 | I1 | T1 | **P4** | G1 | TC0 | M2 | **Yes** | DevEval; RepoExec |
| 43 | EasyLink | `Huang2025` | L1 | O1 | N1 | I1 | T9 | P1 | G2 | TC0 | M2 | **Yes** | 20 projects (issue–commit linking) |
| 44 | AlphaTrans | `Ibrahimzada2025` | L6 | O5 | N5 | I1 | T5 | P2 | G1 | TC1 | M2 | **Yes** | Java→Python translation projects |
| 45 | AlignCoder | `JiangAlignCoder2025` | L6 | O6 | N7 | I1 | T1 | **P4** | G1 | TC1 | M2 | **Yes** | CrossCodeEval; RepoEval |
| 46 | CodeRCSG | `JiangCrossLingual2024` | L6 | O1 | N1 | I8 | T12 | P1 | G1 | TC1 | M2 | **Yes** | 7 languages (C, C++, C#, Java, JS, PHP, Python) |
| 47 | COSIL | `JiangIssueGraph2025` | L6 | O4 | N4 | I2 | T2 | P3 | G1 | TC0 | M3 | **Yes** | SWE-bench Lite |
| 48 | Hydra | `LeAnh2026` | L6 | O5 | N11 | I1 | T3 | P1 | G1 | TC0 | M2 | **Yes** | RepoExec; DevEval |
| 49 | KTester | `LiKTester2026` | L12 | O5 | N5 | I12 | T6 | P2 | G1 | **TC3** | M2 | **Yes** | HITS baseline; 6 metrics |
| 50 | IRCoCo | `LiBolunIRCoCo2024` | L1 | O4 | N1 | I3 | T1 | P1 | G1 | TC0 | **M1** | **Yes** | Py150 (BLEU evaluator) |

---

## 41. Hostnik & Robnik-Šikonja (`Hostnik2025`) — Expert Systems with Applications 2025

- **L1 / O1 / N1 / I7 / T1 / P1 / G1 / TC1 / M2.**
- **I7** — hybrid in-context & attention-fusion integration.
- **G1** — 64-token fixed-size chunks.
- **TC1** — Faiss IVF-HNSW index built offline; "suitable for local execution" on consumer hardware
  without a GPU.
- **Delta (Ablation = Yes, In-context RAG vs baseline, GPTSC9 Tier-1 164 M model, RepoEval):**
  EM(line) 23.2 vs 18.0 → **+5.2**; ES(line) 25.0 vs 19.9 → **+5.1**; PS(line) 21.4 vs 16.1 → **+5.3**;
  EM(api) 15.0 vs 8.8 → **+6.2**; ES(api) 16.3 vs 10.1 → **+6.2**; PS(api) 13.5 vs 7.3 → **+6.2**.
  Abstract: *"In-context RAG improves the baseline by over 26 % (relative)."*
- **Cost:** indexing time n/s; latency n/s;
  **index size 12 GiB (StarCoder tokenization, 18 B tokens) / 18 GiB (GPT-2 tokenization, 27 B tokens)**;
  **token overhead 64 tokens/call (Tier 1) or 128 tokens/call (Tier 2/3) ≈ 16.6 % of the 384-token
  window**; training 38 h for 72 B tokens.

---

## 42. InlineCoder (`HuInline2026`) — 2026

- **L6 / O2 / N7 / I1 / T1 / P4 / G1 / TC0 / M2.**
- **N7** — two-stage query-enhancement retrieval: draft → confidence-guided refinement → bidirectional
  call inlining.
- **P4** — multi-stage sequential pipeline.
- **TC0** — evolution not discussed.
- **Delta (Ablation = Yes, vs same-LLM "Vanilla" baseline — same first stage, no inlining/refinement):**
  - **DevEval**: DeepSeek-V3 EM **+0.11**, ES **+4.30**, BLEU **+4.48**, ID.F1 +1.02;
    Qwen3-Coder EM +1.37, ES **+7.37**, BLEU **+6.81**, ID.F1 +1.99;
    GPT5-mini EM **+0.11**, ES **+6.89**, BLEU +3.79, ID.F1 +1.02
  - **RepoExec**: DeepSeek-V3 EM +1.37, ES **+7.38**, BLEU **+11.84**, ID.F1 +0.34;
    Qwen3-Coder EM +0.91, ES +4.24, BLEU +3.36, ID.F1 +0.35;
    **GPT5-mini EM 0.00 vs 0.00 → delta = 0.00** ← **NULL**;
    ES **+24.80**, BLEU **+24.27**, ID.F1 +0.43
  - Relative BLEU gains up to **+49.34 %** averaged across models on RepoExec.
- **Cost:** all four fields n/s (A40 GPUs, up to 400 000-token context).

---

## 43. EasyLink (`Huang2025`) — ICSE 2026

- **L1 / O1 / N1 / I1 / T9 / P1 / G2 / TC0 / M2.**
- **G2** — commit messages as human-written NL summaries of code changes (abstracted/distilled).
- **Delta (Ablation = Yes, EasyLink = Stage 1 retrieval + Stage 2 LLM reranking, vs Vector DB = Stage 1 only):**
  - **P@1 75.03 % vs 61.57 % → +13.46**; MRR 78.52 % vs 69.21 % → **+9.31**;
    NDCG@1 46.86 % vs 38.85 % → **+8.01**; NDCG@10 51.08 % vs 47.98 % → +3.10;
    **P@10 / Hit@10 / Recall@10: delta = 0.00** ← **NULL by construction** (determined by Stage 1,
    unchanged by reranking — the paper states this explicitly)
  - Same LLM (GPT-4o) on different retrieval outputs: EasyLink **75.03 %** vs EALink+LLM **26.04 %**
    → **+48.99**
- **Cost:** indexing time n/s (total "Test Time" 2.26 h for all 20 projects, includes embedding +
  indexing + retrieval); hardware 2× Intel Xeon Platinum 8480C + 1× NVIDIA H100 80 GB;
  **latency 5.42 s per issue** (vs 0.87 s for Vector DB only);
  **token overhead 1 024 tokens average (758 input + 266 output) ≈ 0.8 % of the 128 k window;
  estimated cost $0.009 per issue**.

---

## 44. AlphaTrans (`Ibrahimzada2025`) — Proc. ACM Softw. Eng. (FSE) 2025

- **L6 / O5 / N5 / I1 / T5 / P2 / G1 / TC1 / M2.**
- **TC1** — "schema" data structure built once; fragments + meta-data.
- **Delta (Ablation = Yes, same LLM DeepSeek-Coder-33b-Instruct, removing the program-transformation
  component):**
  **GS (Graal Success) 24.50 % vs 4.58 % → +19.92**;
  **ATP 2.88 % vs 0.81 % → +2.07**; TPR 9.76 % vs 3.05 % → **+6.71**.
  Second ablation (Table 6): removing **program decomposition** leads to 0 % test-pass rates
  (context-window overflow / hallucination).
- **Cost:** indexing n/s;
  **latency 34 hours average per project (min 3, max 121)** for integrated translation+validation;
  token overhead n/s; **GPT-4o inference cost $14.39 per project**.

---

## 45. AlignCoder (`JiangAlignCoder2025`) — ASE 2025

- **L6 / O6 / N7 / I1 / T1 / P4 / G1 / TC1 / M2.**
- **N7** — two-stage query enhancement (target-intent alignment) before retrieval.
- **P4** — multi-stage sequential.
- **Delta (Ablation = Yes, DeepSeekCoder-7B, CrossCodeEval + RepoEval):**
  EM CrossCodeEval Python 33.92 vs 30.09 → **+3.83**; ES +2.54;
  EM CrossCodeEval Java 28.28 vs 26.37 → +1.91; ES +1.03;
  EM RepoEval Line 49.56 vs 48.81 → **+0.75**; ES +0.45;
  EM RepoEval API 41.88 vs 39.75 → +2.13; ES +1.74.
  Against the strongest RAG baseline (RLCoder) across five models, the paper reports relative EM
  improvements of **12.7 %–18.1 %** (max 18.1 % with DeepSeekCoder-1B on CrossCodeEval Python).
- **Cost:** all four fields n/s (vLLM used for inference acceleration).

---

## 46. CodeRCSG (`JiangCrossLingual2024`) — APSEC 2024

- **L6 / O1 / N1 / I8 / T12 / P1 / G1 / TC1 / M2.**
- **I8** — hybrid in-context, parametric and attention-fusion integration.
- **T12** — retrieval-augmented code generation.
- **Delta (Ablation = Yes, CodeRCSG vs text-only RAG / zero-shot, 4 backbones × 7 languages):**
  - Reported averages: **EM delta > +10.0**, **BLEU delta > +40.0**
  - Per-cell (GPT2-small): C EM +11.76 / BLEU **+52.97**; C++ +14.12 / +40.51; C# +16.35 / +45.02;
    Java +7.57 / +42.41; JavaScript +16.70 / +48.00; PHP +15.26 / +51.63; Python +5.98 / +38.27
  - GPT2-medium: EM +7.33 … +18.18; BLEU +40.95 … +52.26
  - CodeGPT: EM +6.76 … +18.78; BLEU +37.24 … +54.42
  - CodeGEN: EM +13.73 … (C) …
- **Cost:** not captured in the visible extraction — to be confirmed.

---

## 47. COSIL (`JiangIssueGraph2025`) — ASE 2025

- **L6 / O4 / N4 / I2 / T2 / P3 / G1 / TC0 / M3.**
- **O4** — hierarchical file system; *"without … pre-indexing"* → index-free fresh traversal.
- **TC0** — temporal maintenance not framed.
- **M3** — message list (episodic) + contextNodes (semantic).
- **Delta (Ablation = Yes, Qwen2.5-Coder-32B, SWE-bench Lite):**
  - vs **Agentless-FL**: File Top-1 0.613 vs 0.583 → **+0.030**; Top-3 +0.050; Top-5 +0.064;
    MAP +0.036; MRR +0.042;
    **Function Top-1 0.433 vs 0.247 → +0.186**; Top-3 +0.150; Top-5 +0.153; MAP +0.157; MRR **+0.168**
  - vs internal ablation **"w/o Iterative Search"**: Function Top-1 **+0.113**; MAP +0.093; MRR +0.103
- **Cost:** indexing n/s (no pre-indexing); latency n/s;
  **token overhead 0.07 M tokens per instance (DeepSeek-v3-0324); 0.12–0.14 M with other models**.

---

## 48. Hydra (`LeAnh2026`) — 2026

- **L6 / O5 / N11 / I1 / T3 / P1 / G1 / TC0 / M2.**
- **N11** — similarity + dependency-based navigation.
- **T3** — requirement-driven feature engineering and repository evolution.
- **Delta (Ablation = Yes, vs "No Context" baseline, Table 5):**
  - Pass@1 vs Sparse baseline: Qwen2.5-Coder-1.5B 10.32 % vs 4.81 % → **+5.51**;
    Qwen2.5-Coder-7B 16.67 % vs 8.46 % → **+8.21**
  - **Dependency Invocation Rate (DIR, RepoExec)**: 1.5B 44.61 vs 39.93 → **+4.68**;
    7B 53.46 vs 49.67 → **+3.79**
  - Table 2 isolates the **indexing method** (chunking vs structure-aware) as a separate RQ1 ablation.
  - The paper reports that Pass@1 more than doubles for **GPT-4.1 mini** on RepoExec vs the
    no-context baseline.
- **Cost:** indexing n/s; **latency RepoExec mean 362.95 ms / median 277.80 ms (max 1 836.32 ms);
  DevEval mean 432.86 ms / median 221.22 ms (max 21 234.01 ms)**; token overhead n/s.

---

## 49. KTester (`LiKTester2026`) — ICSE 2026

- **L12 / O5 / N5 / I12 / T6 / P2 / G1 / TC3 / M2.**
- **TC3 (Continuous)** — incrementally updatable project knowledge base; *"conducted once per
  project"* for the analysis, with changed entities updated.
- **G1** — CFG construction + intra-procedural slicing to extract minimal usage traces.
- **Delta (Ablation = Yes, same backbone gpt-4o-mini, vs strongest baseline HITS):**
  **CPR 100 % vs 97.82 % → +2.18**; **EPR 76.41 % vs 71.38 % → +5.03**;
  **LC 63.94 % vs 52.27 % → +11.67**; **BC 55.46 % vs 45.93 % → +9.53**;
  **LCP 55.52 % vs 43.85 % → +11.67**; **BCP 47.21 % vs 38.81 % → +8.40**;
  **AvT 152.68 s vs 625.69 s → −473.01 s (improvement)**;
  **AvTC 7.33 vs 15.78 → −8.45 (improvement)**.
- **Cost:** indexing time n/s (indexed once per project, no duration given);
  **latency 152.68 s average per test-generation task**; token overhead n/s.

---

## 50. IRCoCo (`LiBolunIRCoCo2024`) — Proc. ACM Softw. Eng. 1(FSE) 2024

- **L1 / O4 / N1 / I3 / T1 / P1 / G1 / TC0 / M1.**
- **M1 — episodic only**: no semantic store; parametric RL fine-tuning instead.
- **I3** — parametric; token-level MDP state.
- **Delta (Ablation = Yes, vs SFT baseline, same backbone, Py150, BLEU evaluator):**
  - **CodeGPT (124 M)**: Edit-Sim 65.44 % vs 60.66 % → **+4.78**; EM 21.94 % vs 15.65 % → **+6.29**;
    BLEU-4 +5.61; CodeBLEU +3.37
  - **CodeGen (350 M)**: Edit-Sim 64.55 % vs 59.45 % → +5.10; EM 14.46 % vs 10.18 % → **+4.28**;
    BLEU-4 +5.78; CodeBLEU +2.18
  - Paper's abstract quotes relative gains (e.g. EM +40.2 % relative).
- **Cost:** indexing n/s; latency n/s; **token overhead: none** (parametric RL, no retrieved snippets);
  training on NVIDIA A6000 and 3090 GPUs.

---
