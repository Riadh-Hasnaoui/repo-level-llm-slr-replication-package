# STUDY EXTRACTION REGISTER — BATCH 13 (studies 111–120 of 130)

All values transcribed from the supplied extraction files. Parser-verified: 9/9 labels per file.

---

## BATCH-13 REGISTER TABLE

| # | Study | Bib key | L | O | N | I | T | P | G | TC | M | Ablation | Benchmark |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 111 | Beyond More Context | `Yusuf2025` | L1 | O2 | N1 | I1 | T1 | P1 | G1 | TC0 | M2 | **Yes** | JetBrains competition (Python, Kotlin) |
| 112 | CodeS | `ZanCodeS2025` | L6 | O4 | N6 | I11 | T17 | **P4** | G2 | TC0 | M2 | **Yes** | repository generation (100 repos) |
| 113 | RepoCoder | `ZhangRepoCoder2023` | L1 | O6 | N3 | I1 | T1 | P2 | G1 | TC0 | M2 | **Yes** | RepoEval |
| 114 | Oxidizer | `ZhangScalableTrans2025` | L12 | O5 | N5 | I1 | T5 | P2 | G3 | TC0 | M2 | **Yes** | 7 project-translation benchmarks |
| 115 | Gmerge | `ZhangMerge2022` | L11 | O11 | N13 | I1 | T19 | P1 | G1 | TC2 | M2 | **Yes** | merge-conflict resolution benchmark |
| 116 | SWE-agent | `YangSWEAgent2024` | L14 | O4 | N4 | I2 | T2 | P3 | G3 | **TC3** | M1 | **Yes** | SWE-bench Full/Lite; HumanEvalFix |
| 117 | AskGraph | `YangAskGraph2025` | L2 | O3 | N1 | I1 | T4 | P1 | G1 | TC0 | M2 | **No** | Industry benchmark (420 questions) + user study |
| 118 | WeChat RAG | `YangWeChat2025` | L1 | O6 | N9 | I1 | T1 | P1 | G1 | TC0 | M2 | **Yes** | 1 669 internal repositories |
| 119 | Empirical RAG study | `YangEmpiricalRAG2025` | L6 | O6 | N1 | I8 | T12 | P1 | G1 | TC0 | M2 | **Yes** | CONCODE; HearthStone |
| 120 | OrcaLoca | `YuOrcaLoca2025` | L12 | O3 | N16 | I2 | T2 | P3 | G3 | TC2 | M3 | **Yes** | SWE-bench Lite/Common |

---

## 111. Beyond More Context (`Yusuf2025`) — ASE 2025

- **L1 / O2 / N1 / I1 / T1 / P1 / G1 / TC0 / M2.**
- **Delta (Ablation = Yes, no-context baseline vs retrieval strategies, same backbones, chrF):**
  Average Python 0.66 vs 0.57 → **+0.09**; Average Kotlin 0.69 vs 0.65 → **+0.04**;
  Mellum:4b Python 0.69 vs 0.56 → **+0.13**; Mellum:4b Kotlin 0.68 vs 0.64 → **+0.04**;
  Codestral Python 0.71 vs 0.63 → **+0.08**; **Codestral Kotlin 0.71 vs 0.70 → +0.01**;
  Qwen2.5-Coder Python 0.62 vs 0.51 → **+0.11**; Qwen2.5-Coder Kotlin 0.67 vs 0.61 → **+0.06**.
  Abstract: *"16 % improvement over the no-context baseline for Python"*.
- **Cost:** indexing n/s; latency n/s; token overhead n/s (a **2 000-token** conditional threshold
  for Kotlin context selection).

---

## 112. CodeS (`ZanCodeS2025`) — ACM TOSEM 2025

- **L6 / O4 / N6 / I11 / T17 / P4 / G2 / TC0 / M2.**
- **T17** — autonomous repository generation from scratch.
- **N6** — decomposed plan-based retrieval (RepoSketcher → FileSketcher → SketchFiller).
- **Delta (Ablation = Yes, multi-layer sketch vs "Vanilla" without sketching):**
  - **CodeLlama 34B SFT**: SketchBLEU 63.31 % vs 30.45 % → **+32.86**;
    n-gram BLEU +29.00; Weighted BLEU +30.47;
    **Structural Match 71.55 % vs 33.77 % → +37.78**;
    Data-flow Match 64.98 % vs 30.79 % → **+34.19**
  - **GPT-3.5 PE**: SketchBLEU 47.63 % vs 15.24 % → **+32.39**; n-gram BLEU +30.02;
    Weighted BLEU +30.47; **Structural Match +38.80**; Data-flow Match +30.25
  - Paper: SFT lifts SketchBLEU from 45.59 / 46.43 / 49.32 % (7B/13B/34B) to
    54.39 / 57.23 / 63.31 %.
- **Cost:** indexing n/s; latency n/s; token overhead n/s (**average input 1 509 tokens** per
  README); fine-tuning batch 8, lr 5e-5, **100 repositories** used for training.

---

## 113. RepoCoder (`ZhangRepoCoder2023`) — EMNLP 2023

- **L1 / O6 / N3 / I1 / T1 / P2 / G1 / TC0 / M2.**
- **N3** — reactive: the previous prediction constructs the next query.
- **Delta (Ablation = Yes, GPT-3.5-Turbo on RepoEval, Iter-2 vs In-File):**
  Line Completion EM 56.81 % vs 40.56 % → **+16.25**; ES +10.05;
  API Completion EM 49.19 % vs 34.06 % → **+15.13**; ES +11.21;
  **Function Body Pass Rate 42.63 % vs 23.32 % → +19.31**.
  CODEGEN-MONO-6B: Line EM +12.50; API EM +12.69.
- **Cost:** indexing n/s; latency n/s — *"improving time efficiency is another important topic
  that is out of the scope of our current paper"* (explicit acknowledgement that the iterative
  design has latency implications that the paper does not measure);
  **token overhead 2 048 tokens (GPT-3.5-Turbo), 1 024 (CODEGEN)** — half the prompt length.

---

## 114. Oxidizer (`ZhangScalableTrans2025`) — Proc. ACM Program. Lang. 9(PLDI) 2025

- **L12 / O5 / N5 / I1 / T5 / P2 / G3 / TC0 / M2.**
- **Delta (Ablation = Yes, same Claude 3 Sonnet, component ablations):**
  - % Equivalent Functions: 73 % vs (No Type Check) 62 % → **+11**;
    vs (No Feature Map) **0 % → +73**; vs (No Semantics-Driven) 72 % → **+1**
  - % Equivalent LoC: 67 % vs (No Type Check) 60 % → **+7**;
    vs (No Feature Map) **0 % → +67**; vs (No Semantics-Driven) 66 % → **+1**
  - % Compiled Functions: 98 % vs (No Feature Map) **27 % → +71**;
    % Compiled LoC: 97 % vs **20 % → +77**
  - Paper: type-compatibility checks *"improve function equivalence rate for five out of our seven
    benchmarks, usually by 5–35 %"*; feature mapping is *"absolutely critical"*.
- **Cost:** indexing n/s; latency n/s (**2.65 queries on average to repair a non-equivalent
  function**); token overhead n/s.

---

## 115. Gmerge (`ZhangMerge2022`) — ISSTA 2022

- **L11 / O11 / N13 / I1 / T19 / P1 / G1 / TC2 / M2.**
- **T19** — automated merge-conflict resolution.
- **O11** — native version control repository history.
- **N13** — search-expand-refine navigation.
- **TC2** — the repository history is re-read at merge time.
- **Delta (Ablation = Yes, GPT-3, representation/prompt ablations):**
  - **Prompt content context**: Maximal Test with heuristics 64.6 % vs First Pair context 44.1 % →
    **+20.5**
  - **Prompt filtering heuristics**: with heuristics 64.6 % vs without 60.4 % → **+4.2**
  - **Example-based learning**: one-shot 64.6 % vs zero-shot 40.0 % → **+24.6**
- **Cost:** indexing n/s; latency n/s (queries described as "inexpensive"; trials on a standard
  Windows VM); token overhead n/s (**fixed 2 048-token window**, with heuristics ensuring the
  gathered context fits).

---

## 116. SWE-agent (`YangSWEAgent2024`) — NeurIPS 2024

- **L14 / O4 / N4 / I2 / T2 | P3 | G3 | TC3 | M1.**
- **TC3 (Continuous)** — the live environment stays synchronised.
- **M1 — episodic only** (no separate semantic store).
- **Delta (Ablation = Yes — the richest interface ablation in the corpus):**
  - SWE-bench Lite % Resolved, GPT-4 Turbo: **18.00 % vs Shell-only 11.00 % → +7.0**;
    **Avg. cost $1.67 vs $1.46 → +$0.21**;
    **vs RAG baseline 2.67 % → +15.33**
  - HumanEvalFix Pass@1: Python 87.7 % vs 47.0 % → **+40.7**; JS 89.7 % vs 48.2 % → **+41.5**;
    Java 87.9 % vs 50.0 % → **+37.9**
  - **Interface component ablations** (% Resolved, SWE-bench Lite):
    | Component | With | Without | Δ |
    |---|---|---|---|
    | Linting guardrail | 18.0 % | 15.0 % | **+3.0** |
    | `edit` file-editor command | 18.0 % | 10.3 % (bash only) | **+7.7** |
    | Summarized vs iterative search | 18.0 % | 12.0 % | **+6.0** |
    | Search vs no search | 18.0 % | 15.7 % | **+2.3** |
    | 100-line vs 30-line viewer | 18.0 % | 14.3 % | **+3.7** |
    | 100-line vs full-file viewer | 18.0 % | 12.7 % | **+5.3** |
    | Last 5 obs. vs full history | 18.0 % | 15.0 % | **+3.0** |
    | With vs without demonstration | 18.0 % | 16.3 % | **+1.7** |
- **Cost:** indexing n/s; latency n/s (**median $1.21 and 12 steps** per successful run;
  a **$4.00 budget limit** ≈ 30–40 turns); token overhead n/s (search results curbed to "50 or
  fewer"; old observations collapsed).

> **SWE-agent's interface ablation is the single best-evidenced source for the
> "agent-computer interface" design principle in the corpus**, and it is directly quotable for
> the Sec. 8.3 decision table: the *file-editor command* is the single most valuable component
> (**+7.7**), and a *bounded* viewer and a *bounded* history are both better than unbounded
> alternatives (100 lines > full file: +5.3; last 5 observations > full history: +3.0). This is
> **independent, primary-source evidence for the "selective context" principle** established
> earlier from Repoformer, SWE-Pruner, Agentless and RRG.

---

## 117. AskGraph (`YangAskGraph2025`) — ICSME 2025

- **L2 / O3 / N1 / I1 / T4 / P1 / G1 / TC0 / M2.**
- **Delta (Ablation = No — absolute scores only):**
  - Perfect Accuracy (Jaccard = 1), industry benchmark (420 questions):
    **GPT-4o 44.2 % (186/420)**; LLaMA3-70B 30.5 % (128/420); GPT-3.5-turbo 24.3 % (102/420)
  - Median Jaccard (GPT-4o): Simple **1.00**; Intermediate 0.88; Advanced 0.43; **Complex 0.00**
  - Executable Query Rate: GPT-4o 380/420; GPT-3.5-turbo 371/420; LLaMA3-70B 347/420
  - User evaluation: 36.4 % correct response rate (vs 44.2 % on the benchmark, same GPT-4o)
- **Cost:** indexing n/s;
  **graph scale 2 751 nodes / 7 722 relationships (jsoncpp); 500 K+ nodes and 2 M+ edges for the
  industrial Philips Healthcare codebase**;
  latency n/s (**10-second timeout** per Neo4j query; *"most well-formed queries complete well
  within this time"*); token overhead n/s.

> **AskGraph is the second industrial evaluation in the corpus** (Philips Healthcare,
> 500 K+ nodes / 2 M+ edges) and its **median Jaccard similarity falls to 0.00 on "Complex"
> questions** — a candid, quantified statement of the limitation of LLM-generated graph queries
> on hard dependency questions. Useful, non-promotional evidence for the Sec. 8.2 gaps.

---

## 118. WeChat RAG (`YangWeChat2025`) — 2025

- **L1 / O6 / N9 / I1 / T1 / P1 / G1 / TC0 / M2.**
- **Delta (Ablation = Yes, base vs RAG configurations, 26 LLMs):**
  - *Single retriever (GTE-Qwen)*: DeepSeek-V3-671B CodeBLEU 60.28 vs 35.23 → **+25.05**,
    ES +18.26; Qwen2.5-Coder-14B CB 51.12 vs 29.79 → **+21.33**, ES +13.40;
    Llama-3.1-8B CB 53.47 vs 34.02 → **+19.45**, ES +9.33
  - *Hybrid (BM25 + GTE-Qwen)*: DeepSeek-V3-671B CB 63.62 vs 35.23 → **+28.39**, ES +20.41;
    Qwen2.5-Coder-32B CB 63.73 vs 38.05 → **+25.68**, ES +14.36
- **Cost:** indexing n/s (**1 669 internal repositories collected and processed**);
  latency n/s (8× A100 + 16× H20 for inference); token overhead n/s (**4 retrieved results, prompt
  kept under 2 k tokens**).

---

## 119. Empirical RAG study (`YangEmpiricalRAG2025`) — ACM TOSEM 2025

- **L6 / O6 / N1 / I8 / T12 / P1 / G1 / TC0 / M2.**
- **T12** — retrieval-augmented code generation.
- **Delta (Ablation = Yes, same model, with vs without BM25 retrieval):**
  - *CONCODE*: EM 23.35 vs 21.45 → **+1.90**; BLEU 40.42 vs 36.93 → **+3.49**;
    Edit Distance 21.91 vs 23.12 → **−1.21 (improvement)**; SimAST +1.03; CodeBLEU +3.33
  - *HearthStone*: EM 22.73 vs 19.70 → **+3.03**; BLEU 64.35 vs 55.96 → **+8.39**;
    ED 14.95 vs 19.76 → **−4.81 (improvement)**; SimAST 63.65 vs 55.14 → **+8.51**;
    CodeBLEU +5.31
- **Cost:** indexing n/s (the paper reports per-query retrieval cost instead of one-time indexing);
  **latency ≈ 4 s per instance for the retrieval phase** (199.25 s / 50),
  **≈ 0.38 s for the generation phase**;
  token overhead n/s (truncates above 5 results on HearthStone);
  training 285 min, inference 763 s (CONCODE SIF).

> **The WeChat paper states plainly:** *"Retrieving similar code snippets for just one instance
> takes about 4 s … which is intolerable in a real-world code generation scenario."*
> → This is a **first-party admission of a deployment-level cost problem**, quotable verbatim in
> the Sec. 8.2 cost gap discussion. It is much stronger than the review's own appeal.

---

## 120. OrcaLoca (`YuOrcaLoca2025`) — ICML 2025

- **L12 / O3 / N16 / I2 / T2 / P3 / G3 / TC2 / M3.**
- **Delta (Ablation = Yes, same Claude-3.5-Sonnet backbone):**
  - SWE-bench Lite: Resolved Rate 41.00 % vs Agentless-1.5 34.67 % → **+6.33**;
    Function Match Rate 65.33 % vs 58.67 % → **+6.67**;
    Function Match Precision 38.34 % vs 33.72 % → **+4.62**
  - *Component ablations* (SWE-bench Common, Func. Match Rate, full = 76.34 %):
    **w/o priority scheduling → 73.12 % (−3.22)**;
    **w/o file & class decomposition → 72.04 % (−4.30)**;
    **w/o disambiguation decomposition → 70.97 % (−5.37)** (largest contributor);
    **w/o context pruning → 72.04 % (−4.30)**
- **Cost:** indexing n/s; latency n/s;
  **$0.87 per instance for searching, $0.90 for editing, $1.77 total**; token overhead n/s.

> **Note the sign convention:** the component ablations are reported as *removals*, so a negative
> delta there means the removed component was **helping**. The largest contributor is
> **disambiguation decomposition (−5.37 when removed)** and, notably, **context pruning
> (−4.30 when removed)** — a sixth independent confirmation of the selective-context principle.

---
