# STUDY EXTRACTION REGISTER — BATCH 14 (studies 121–130 of 130) — **INGESTION COMPLETE**

All values transcribed from the supplied extraction files. Parser-verified: 9/9 labels per file.

---

## BATCH-14 REGISTER TABLE

| # | Study | Bib key | L | O | N | I | T | P | G | TC | M | Ablation | Benchmark |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 121 | LongCodeZip | `ShiLongCodeZip2025` | L8 | O2 | N11 | I1 | T1 | P1 | G3 | TC0 | M2 | **Yes** | Long Code Completion; RepoQA |
| 122 | RLPG | `Shrivastava2023` | L7 | O1 | N7 | I1 | T1 | P1 | G2 | TC1 | M2 | **Yes** | repo-wise / hole-wise completion |
| 123 | CITYWALK | `ZhangCITYWALK2025` | L13 | O6 | N16 | I13 | T6 | **P4** | G1 | TC0 | M3 | **Yes** | C++ projects |
| 124 | PATCH | `ZhangPATCH2025` | L8 | O2 | N11 | I13 | T14 | **P4** | G3 | TC0 | M3 | **Yes** | 28 226 bug-fixing instances |
| 125 | RefTest | `ZhangRefTest2025` | L10 | O16 | N5 | I13 | T6 | P2 | G3 | TC2 | M3 | **Yes** | 12 open-source projects (DeepSeek-V2.5) |
| 126 | FastCoder | `ZhaoFastCoder2025` | L1 | O8 | N10 | **I7** | T1 | P2 | G1 | TC0 | M3 | **Yes** | DevEval; RepoEval |
| 127 | CodeAgent | `ZhangCodeAgent2024` | L10 | O2 | N16 | I2 | T21 | P3 | G3 | TC0 | M3 | **Yes** | CodeAgentBench; HumanEval |
| 128 | HCP | `ZhangHCP2025` | L2 | O5 | N2 | I1 | T1 | P1 | G1 | TC0 | M2 | **Yes** | 6 LLMs, Top-k=5 / Top-p=0.3 |
| 129 | CodeRAG | `ZhangCodeRAG2025` | L6 | O6 | N11 | I1 | T1 | P1 | G1 | TC0 | M2 | **Yes** | ReccEval; CCEval |
| 130 | AutoCodeRover | `ZhangAutoCodeRover2024` | L12 | O4 | N4 | I2 | T2 | P3 | G1 | TC1 | M3 | **Yes** | SWE-bench Lite / Full |

---

## 121. LongCodeZip (`ShiLongCodeZip2025`) — 2025

- **L8 / O2 / N11 / I1 / T1 / P1 / G3 / TC0 / M2.**
- **Delta (Ablation = Yes, vs No Compression):**
  - *Long Code Completion*: DeepSeek-Coder-6.7B ES 60.58 vs 57.14 → **+3.44**, EM +1.00;
    Qwen2.5-Coder-7B ES +1.19, EM +0.60;
    **Seed-Coder-8B ES 63.11 vs 64.04 → −0.93; EM 37.40 vs 40.20 → −2.80** ← **NEGATIVE on one backbone**
  - *Long Module Summarization (CompScore)*: DeepSeek-Coder-6.7B 28.01 vs 19.09 → **+8.92**;
    Qwen2.5-Coder-7B +0.47; Seed-Coder-8B 55.07 vs 44.95 → **+10.12**
  - *RepoQA*: DeepSeek-Coder-6.7B 75.3 vs 38.3 → **+37.0**; Qwen2.5-Coder-7B +1.2;
    Seed-Coder-8B 80.7 vs 69.0 → **+11.7**
- **Cost:** training-free, plug-and-play (no indexing cost);
  **latency 2.58 s compression overhead per query**;
  **token budget B = 2 000 (completion, RepoQA) to 5 000 (summarization)**;
  paper headline: **4.3× compression ratio, generation time 15.7 s → 6.6 s**.

---

## 122. RLPG (`Shrivastava2023`) — ICML 2023

- **L7 / O1 / N7 / I1 / T1 / P1 / G2 / TC1 / M2.**
- **Delta (Ablation = Yes, vs Codex baseline):**
  code-davinci-001: Success Rate hole-wise 68.51 % vs 58.73 % → **+9.78**;
  repo-wise 69.26 % vs 60.64 % → **+8.62**;
  Normalized Edit Distance 22.55 % vs 30.73 % → **−8.18 (improvement)**;
  code-cushman-001: Success Rate 64.74 % vs 58.40 % → **+6.34**.
- **Cost:** indexing n/s (repo-level statistics computed "just once" and cached);
  latency n/s (cached information incurs "no additional computational complexity");
  **token overhead ≈ 2 036 tokens — exactly 50 % of the 4 072-token maximum prompt**.

---

## 123. CITYWALK (`ZhangCITYWALK2025`) — ACM TOSEM 2025

- **L13 / O6 / N16 / I13 / T6 / P4 / G1 / TC0 / M3.**
- **Delta (Ablation = Yes, same GPT-4o):**
  **CSR 83.39 % vs 31.84 % → +51.55**; **EPR 73.35 % vs 29.59 % → +43.76**;
  **CovL 44.46 % vs 19.68 % → +24.78**; **CovB 37.70 % vs 16.15 % → +21.55**.
  Validated across CodeGeeX4, DeepSeek-V3, GPT-3.5.
- **Cost:** indexing n/s;
  **latency 34.59 s per focal method**;
  **token overhead 5 726 tokens per method** — the paper explicitly notes this is *"higher … compared
  to most baselines"*.

---

## 124. PATCH (`ZhangPATCH2025`) — ACM TOSEM 2025

- **L8 / O2 / N11 / I13 / T14 / P4 / G3 / TC0 / M3.**
- **Delta (Ablation = Yes, ChatGPT-3.5-Turbo):**
  Fix@1 33.97 % vs 14.62 % → **+19.35**; Fix@3 +18.09; Fix@5 +17.54;
  Levenshtein 21.44 vs 33.28 → **−11.84**.
  Generalization (Fix@1): CodeLLaMA-13B +9.03 (+92.14 % rel.); CodeLLaMA-7B +6.42;
  Mistral-7B +6.30; CodeGeeX2-6B +3.02;
  **DeepSeek-Coder-1.3B +0.77 (+9.14 % relative)** ← **the effect nearly vanishes on the weakest model**
- **Cost:** indexing n/s (**28 226 bug-fixing instances** in the BFP training corpus);
  latency n/s (collaboration loop capped at **3 interaction turns**);
  token overhead n/s as a total, but **strict per-component caps**: tester 200, developer 500 +
  500, reviewer 200 tokens; buggy snippets > 300 tokens excluded.

---

## 125. RefTest (`ZhangRefTest2025`) — ACM TOSEM 2025

- **L10 / O16 / N5 / I13 / T6 / P2 / G3 / TC2 / M3.**
- **O16** — relational metainfo database (the article's only O16, n = 1).
- **Delta (Ablation = Yes, same DeepSeek-V2.5, vs default RAG):**
  **Compilation and Run Errors 25.9 % vs 76.2 % → −50.3**;
  **Successful Execution 60.2 % vs 15.4 % → +44.8**;
  **Fully Covered 54.2 % vs 13.2 % → +41.0**;
  **Assert Errors 13.9 % vs 8.4 % → +5.5** — the extraction notes this is *expected*, since more
  tests survive to the assertion phase.
- **Cost:** **indexing ≈ 30 s per project** (12 projects);
  **latency 42 s per focal method** (fastest among the compared tools);
  token overhead n/s (context compression via "Class Montage"/"Class Shrink").

---

## 126. FastCoder (`ZhaoFastCoder2025`) — 2025

- **L1 / O8 / N10 / I7 / T1 / P2 / G1 / TC0 / M3.**
- **Delta (Ablation = Yes, DeepSeek-Coder-6.7B) — a pure efficiency result with identical accuracy:**
  - *DevEval*: Decoding speed 11.69 vs 26.15 ms/token → **−14.46**; **Speedup 2.24×**;
    Avg. time 6.0 s vs 13.4 s → **−7.4 s**;
    **Pass@1 27.01 % vs 27.01 % → delta = 0.0**; Average Acceptance Length 2.85 vs 1.89 → **+0.96**
  - *RepoEval*: speed 10.83 vs 25.75 ms/token → **−14.92**; **Speedup 2.38×**;
    time 5.5 s vs 13.2 s → **−7.7 s**; **ES 37.79 % vs 37.79 % → delta = 0.0**
- **Cost:** **indexing ≈ 9 min for the common datastore D_c (The Stack, 0.9 GB) + ≈ 10 s average
  per repository for D_r (60 KB – 289 MB)**; 28 CPU cores;
  **latency 11.69 ms/token (DevEval), 6.0 s per sample**.

---

## 127. CodeAgent (`ZhangCodeAgent2024`) — ACL 2024

- **L10 / O2 / N16 / I2 / T21 / P3 / G3 / TC0 / M3.**
- **T21** — repository-level iterative code generation.
- **Delta (Ablation = Yes, vs "NoAgent", nine backbones):**
  CodeAgentBench Pass@1: GPT-4-turbo 37.6 vs 21.8 → **+15.8**; GPT-3.5-turbo +11.9;
  DeepSeek-33B +10.9; GPT-3-davinci +7.9; WizardCoder-34B +5.0; Code Llama-34B +3.0;
  Claude-2 +2.0; Llama2-70B-chat +2.0;
  **Vicuna-13B 1.0 vs 1.0 → delta = 0.0** ← **NULL**
  HumanEval: GPT-3.5-turbo 82.3 vs 72.6 → **+9.7**; CodeLLaMA-34B +7.9; WizardCoder-34B +6.2;
  DeepSeek-33B +6.1.
- **Cost:** all four fields n/s.

---

## 128. Hierarchical Context Pruning (`ZhangHCP2025`) — AAAI 2025

- **L2 / O5 / N2 / I1 / T1 / P1 / G1 / TC0 / M2.**
- **Delta (Ablation = Yes, vs "Random-All" baseline — random repository concatenation — six LLMs,
  Top-k=5 / Top-p=0.3):**
  | Model | EM Δ | ES Δ |
  |---|---|---|
  | DeepSeek-Coder-1.3B | **+6.70** | +6.41 |
  | DeepSeek-Coder-6.7B | +4.55 | +2.21 |
  | StarCoder2-3B | +4.52 | +1.44 |
  | StarCoder2-7B | +3.77 | +1.55 |
  | CodeGemma-2B | +3.20 | +0.64 |
  | CodeGemma-7B | +4.52 | +1.78 |
- **Cost:** indexing n/s; latency n/s (relative throughput improvements in Fig. 3 only);
  **token overhead ≈ 8 000 tokens — HCP reduces the average input length from ≈ 50 000 tokens
  (full repository) to 8 000, a ≈ 6.25× reduction.**

> **HCP is the strongest possible experimental control for the selective-context principle**:
> the baseline is not a weak system but a *random* concatenation of the same repository files.
> Pruning the same material to the relevant subset beats including everything by **+3.20 to +6.70 EM**
> across six model scales — a **seventh independent primary source** for the principle.

---

## 129. CodeRAG (`ZhangCodeRAG2025`) — EMNLP 2025

- **L6 / O6 / N11 / I1 / T1 / P1 / G1 / TC0 / M2.**
- **Delta (Ablation = Yes, Qwen2.5-Coder-7B, vs Zero-Shot):**
  - *ReccEval*: Code Match EM 47.48 % vs 11.48 % → **+36.00**; ES +23.10;
    ID-EM 55.47 % vs 18.37 % → **+37.10**; ID-F1 +32.25
  - *CCEval*: Code Match EM 35.20 % vs 11.11 % → **+24.09**; ES +16.74;
    ID-EM 45.97 % vs 18.37 → **+27.88**; ID-F1 +22.12
- **Cost:** indexing n/s; **latency 0.23 s per query** (excluding LLM generation) — the authors note
  this is *"close to RepoCoder and RepoFuse"* despite the more complex multi-path pipeline;
  token overhead n/s (top-10 snippets retained).

---

## 130. AutoCodeRover (`ZhangAutoCodeRover2024`) — ISSTA 2024

- **L12 / O4 / N4 / I2 / T2 / P3 / G1 / TC1 / M3.**
- **Delta (Ablation = Yes, same GPT-4 backbone, AST representation vs SWE-agent's flat file view):**
  - **SWE-bench Lite**: Resolved Rate 19.00 % vs 18.00 % → **+1.00**;
    **Avg Tokens 37 k vs 245 k → −208 k (−85 %)**;
    **Avg Cost $0.43 vs $2.51 → −$2.08 (−83 %)**
  - **Full SWE-bench**: Resolved Rate 12.42 % vs 12.47 % → **−0.05**;
    **Tokens 39 k vs 240 k → −201 k**; **Cost $0.45 vs $2.46 → −$2.01**
  - Internal module ablation (SBFL, on Lite): Resolved 22.00 % vs 19.00 % → **+3.00**;
    **Avg time 250 s vs 195 s → +55 s**; tokens 40 k vs 37 k → +3 k
- **Cost:** indexing n/s (AST parsing happens locally when requests are processed);
  **latency 195 s per issue (Lite), 248 s (Full), 520 s (AutoCodeRover@3)**;
  **token overhead 37 k–39 k per issue**.

> **AutoCodeRover is the single most striking cost result in the corpus**: the AST-based
> representation **matches** SWE-agent's resolution rate (19.00 % vs 18.00 % on Lite;
> 12.42 % vs 12.47 % on Full — statistically indistinguishable) while using **85 % fewer tokens**
> and **83 % less money**. This is the strongest available evidence for the design claim that
> *representation structure can substitute for retrieval volume*, and it deserves explicit
> discussion in Sec. 8.

---

## FINAL INGESTION STATUS

**130 / 130 studies ingested.** Parser-verified: **COMPLETE 130/130, INCOMPLETE 0.**
