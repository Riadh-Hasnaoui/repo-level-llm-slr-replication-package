# STUDY EXTRACTION REGISTER — BATCH 4 (studies 31–40 of 130)

All values transcribed from the supplied extraction files. Parser-verified: 9/9 labels per file.

---

## BATCH-4 REGISTER TABLE

| # | Study | Bib key | L | O | N | I | T | P | G | TC | M | Ablation | Benchmark |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 31 | CECoder | `He2025` | L1 | O2 | N3 | I1 | T3 | P2 | G1 | TC0 | M2 | **Yes** | DevEval |
| 32 | MetaGPT | `HongMetaGPT2023` | L10 | O13 | N5 | I12 | T17 | P2 | G3 | TC2 | M3 | **Yes** | HumanEval; MBPP; SoftwareDev |
| 33 | LSPRAG | `GoLSPRAG2025` | L5 | O7 | N5 | I1 | T6 | P2 | G1 | **TC3** | M2 | **Yes** | Black (Python); Commons CLI (Java); Cobra (Golang) |
| 34 | SECRET | `GuSECRET2025` | L6 | O8 | N1 | I1 | T7 | P1 | G1 | TC0 | M2 | **Yes** | CodeSearchNet (Python, 400k snippets) |
| 35 | AllianceCoder / REPOEXEC | `GuRetrievalStudy2025` | L4 | O1 | N6 | I1 | T1 | P1 | G1 | TC1 | M2 | **Yes** | RepoExec; CoderEval |
| 36 | LongCoder | `GuoLongCoder2023` | L1 | O4 | N2 | I1 | T1 | P1 | G1 | TC0 | M2 | **Yes** | Long Code Completion (Python/Java/C#) |
| 37 | UniXcoder | `GuoUniXcoder2022` | L1 | O1 | N1 | I3 | T1 | P1 | G1 | TC1 | M2 | **Yes** | POJ-104; BigCloneBench; CosQA; AdvTest; CSN; PY150; JavaCorpus |
| 38 | GraphCodeBERT | `GuoGraphCodeBERT2021` | L8 | O1 | N1 | I8 | T10 | P1 | G1 | TC0 | M2 | **Yes** | CodeSearchNet (2.3M functions, 6 languages) |
| 39 | FT2Ra | `GuoFT2Ra2024` | L1 | O1 | N1 | I5 | T1 | P2 | G1 | TC1 | M2 | **Yes** | not stated in extraction |
| 40 | REPOEXEC / DepIT | `Hai2025` | L5 | O5 | N5 | I6 | T1 | P2 | G3 | TC1 | M3 | **Yes** | 18 evaluated models; 154 818 functions |

---

## 31. CECoder (`He2025`) — ISSREW 2025

- **L1 / O2 / N3 / I1 / T3 / P2 / G1 / TC0 / M2.**
- **O2** — inverted lexical index over a corpus built with a **500-line sliding window, 50-line
  stride**; top-10 snippets selected for the prompt.
- **N3** — reactive: initial retrieval → parse the draft into invocation-centred blocks →
  fine-grained re-retrieval.
- **TC0** — retrieval corpus construction is a preparatory stage; no evolution/staleness discussion.
- **Delta (Ablation = Yes, vs Direct Generation — same LLM, no retrieval):**
  - **GPT-3.5-Turbo**: EM 4.39 vs 0.33 → **+4.06**; ES 41.97 vs 31.26 → **+10.71**;
    Pass@1 27.01 vs 14.19 → **+12.82**; Pass@5 31.41 vs 17.76 → +13.65; Pass@10 33.20 vs 19.31 → +13.89;
    **Recall@1 39.25 vs 15.27 → +23.98**; Recall@5 43.02 vs 17.37 → **+25.65**;
    Recall@10 44.08 vs 18.27 → **+25.81**
  - **Code Llama-7B**: EM 3.43 vs 0.69 → +2.74; ES 38.19 vs 33.74 → +4.45;
    Pass@1 17.37 vs 12.16 → +5.21; Pass@5 24.69 vs 18.12 → +6.57; Pass@10 28.32 vs 21.08 → +7.24;
    Recall@1 26.31 vs 17.56 → +8.75; Recall@5 36.78 vs 22.50 → **+14.28**;
    Recall@10 39.91 vs 25.26 → **+14.65**
- **Cost:** all four fields not specified.

---

## 32. MetaGPT (`HongMetaGPT2023`) — ICLR 2024

- **L10 / O13 / N5 / I12 / T17 / P2 / G3 / TC2 / M3.**
- **O13** — global shared message pool (the inter-agent message pool).
- **I12** — structured working memory (PRD, System Design, interface specs, message pool).
- **TC2** — executable-feedback mechanism: a failed execution triggers update, up to 3 retries.
- **Delta (Ablation = Yes, GPT-4):**
  - **Executable feedback**: Pass@1 HumanEval 85.9 % vs 81.7 % → **+4.2**;
    MBPP 87.7 % vs 82.3 % → **+5.4**;
    Executability (SoftwareDev) 3.75 vs 3.67 → +0.08;
    **Human Revision Cost 0.83 vs 2.25 → −1.42**;
    **Running time 541 s vs 503 s → +38 s**;
    **Token usage 31 255 vs 24 613 → +6 642 tokens**
  - **Role specialization** (4 roles vs Engineer only): Executability **4.0 vs 1.0 → +3.0**;
    Human Revision Cost **2.5 vs 10 → −7.5**
- **Cost:** indexing n/s; **latency 541 s per software project**;
  **token overhead 31 255 tokens per project; 124.3 tokens per line of code generated**.

---

## 33. LSPRAG (`GoLSPRAG2025`) — ICSE 2026

- **L5 / O7 / N5 / I1 / T6 / P2 / G1 / TC3 / M2.**
- **O7** — LSP-indexed workspace (standalone language-server back-ends on demand).
- **TC3 (Continuous)** — *"when code is modified within a file, LspRag notifies the corresponding
  language server. The server … analyzes the file and returns a set of diagnostics."* → the index
  stays synchronised in real time.
- **Delta (Ablation = Yes, vs Naive baseline — same prompt template without LSP context):**
  - Python (Black, GPT-4o): Line Coverage 48.10 % vs 23.56 % → **+24.54**;
    Valid Rate 85.15 % vs 56.58 % → **+28.57**
  - Java (Commons CLI, GPT-4o): Line Coverage 34.69 % vs 12.71 % → **+21.98**;
    Valid Rate 48.12 % vs 32.61 % → +15.51
  - Golang (Cobra, GPT-4o): Line Coverage 27.60 % vs 2.72 % → **+24.88**;
    Valid Rate 33.27 % vs 1.79 % → **+31.48**
- **Cost:** indexing n/s (off-the-shelf LSP back-ends on demand);
  **latency 28.27 s average per focal method, of which ~70 % (~20 s) is LLM API time**;
  **token overhead 4 497 tokens average per focal method — a 39 % reduction vs generic RAG
  (CodeQA) while delivering 135 % higher coverage**.

---

## 34. SECRET (`GuSECRET2025`) — ICSE 2025

- **L6 / O8 / N1 / I1 / T7 / P1 / G1 / TC0 / M2.**
- **O8** — segmented hash lookup tables (segmented deep hashing).
- **TC0** — no evolution mechanism.
- **Delta (Ablation = Yes, CoSHC + SECRET vs CoSHC baseline, 128-bit hash codes, Python):**
  - **CodeBERT**: R@1 0.447 vs 0.455 → **−0.008 (−1.8 %)**;
    MRR 0.547 vs 0.562 → **−0.015 (−2.7 %)**; NDCG@10 0.589 vs 0.605 → **−0.016 (−2.6 %)**
  - **GraphCodeBERT**: R@1 0.479 vs 0.489 → **−0.010 (−2.0 %)**;
    MRR 0.580 vs 0.597 → **−0.017 (−2.8 %)**; NDCG@10 0.620 vs 0.640 → **−0.020 (−3.1 %)**
  - Paper's own framing: *"SECRET can preserve at least 97.0 % of the performance … overall
    performance drop of only around 2 %."*
- **Cost:** indexing n/s (10 epochs base / 100 epochs hashing training; Tesla V100);
  **latency 0.78 ms per query** (7.8 s for 10 000 queries over a 400 000-snippet database,
  **down from 280.1 s = −97.2 %**); token overhead n/s.

---

## 35. AllianceCoder / REPOEXEC (`GuRetrievalStudy2025`)

- **L4 / O1 / N6 / I1 / T1 / P1 / G1 / TC1 / M2.**
- **L4** — LLM-generated API descriptions used as the retrieval bridge; the retrieved unit is the
  API implementation.
- **N6** — decomposed plan-based retrieval (planned steps → generated API descriptions → API
  retrieval).
- **TC1** — API descriptions and vectors "stored in advance".
- **Delta (Ablation = Yes, AllianceCoder vs ContextLLM, same LLM):**
  - **GPT-4o mini**: RepoExec Pass@1 34.93 % vs 29.01 % → **+5.92**; Pass@3 +6.20; Pass@5 +3.38;
    CoderEval Pass@1 36.52 % vs 30.43 % → **+6.09**; Pass@3 +3.48; Pass@5 +3.47
  - **Gemini 1.5 Flash**: RepoExec Pass@1 35.49 % vs 30.99 % → +4.50; Pass@3 +5.08; Pass@5 +5.36;
    CoderEval Pass@1 24.78 % vs 23.04 % → **+1.74**; Pass@3 +0.43; **Pass@5 +0.43**
- **Cost:** all four fields not specified.

> **System attribution — RESOLVED. `GuRetrievalStudy2025` = AllianceCoder; `Hai2025` = REPOEXEC.
> These are two different systems, not the same one. Verified by reading both files in full:**
> - `GuRetrievalStudy2025` (Gu, Wenchao et al., *"What to Retrieve for Effective Retrieval-Augmented
>   Code Generation? An Empirical Study and Beyond"*) — the proposed system is **AllianceCoder**:
>   L4 (LLM-generated natural-language API descriptions), O1 (vectors "stored in advance"),
>   N6 (decompose into implementation steps → generate API descriptions → retrieve APIs),
>   I1. Backbones GPT-4o Mini + Gemini 1.5 Flash (Tier 3), with **UniXcoder (Tier 1) used for
>   the retrieval/embedding phase only**. Benchmarks: CoderEval, RepoExec.
> - `Hai2025` (Hai, Nam Le et al., *"On the Impacts of Contexts on Repository-Level Code
>   Generation"*) — the proposed system is **REPOEXEC**: L5 (tree-sitter AST + call-graph static
>   analysis + test-execution diagnostics), O5 (function-level snippet corpus + repository graph),
>   N5 (deterministic call-graph traversal + reactive multi-round debugging),
>   I6 (BasePrompt/InstructPrompt + multi-round trajectory + LoRA instruction tuning).
>   Benchmarks: 18 models, 154 818 functions; DepIT instruction tuning.
>
> **The earlier "naming overlap" flag was an error on my part and is withdrawn.** The only genuine
> observation is that the AllianceCoder paper *uses the RepoExec benchmark*, which is why the
> benchmark name appears in both extraction files. `REPOEXEC` (the system, `Hai2025`) and `RepoExec`
> (the benchmark, used by AllianceCoder) are different artifacts.

---

## 36. LongCoder (`GuoLongCoder2023`) — ICML 2023

- **L1 / O4 / N2 / I1 / T1 / P1 / G1 / TC0 / M2.**
- **N2** — rule-based traversal via tree-sitter AST parsing to identify globally accessible
  statements (imports, class/function definitions).
- **TC0** — evolution not discussed.
- **Delta (Ablation = Yes, vs "w/o out-of-window context", i.e. limited to a 512-token window):**
  - Python: EM 17.61 % vs 16.66 % → **+0.95**; ES 55.07 % vs 50.63 % → **+4.44**
  - Java: EM 25.96 % vs 24.17 % → **+1.79**; ES 60.81 % vs 55.97 % → **+4.84**
  - C#: EM 31.22 % vs 28.81 % → **+2.41**; ES 64.18 % vs 57.79 % → **+6.39**
- **Cost:** indexing n/s; **latency 812 ms per example** (150 M model; UniXcoder 750 ms);
  **token overhead 80 tokens (16 bridge + 64 memory) ≈ 1.95 % of the 4 096-token window**.

---

## 37. UniXcoder (`GuoUniXcoder2022`) — ACL 2022

- **L1 / O1 / N1 / I3 / T1 / P1 / G1 / TC1 / M2.**
- **I3** — parametric; **Tier 1** pre-trained encoder.
- **Delta (Ablation = Yes, full vs "without AST"):**
  MAP@R POJ-104 90.52 vs 88.74 → +1.78; F1 BigCloneBench 95.2 vs 95.0 → **+0.2**;
  MRR CosQA 70.1 vs 68.7 → +1.4; MRR AdvTest 41.3 vs 40.3 → +1.0; MRR CSN 74.4 vs 74.2 → **+0.2**;
  **BLEU-4 summarization 19.30 vs 19.33 → −0.03** ← **NEGATIVE**;
  **EM generation 22.60 vs 22.60 → 0.00** ← **NULL**;
  EM completion PY150 43.12 vs 42.56 → +0.56; EM JavaCorpus 32.90 vs 32.63 → +0.27;
  **Overall MAP zero-shot search 20.45 vs 17.06 → +3.39**.
- **Delta (Ablation = Yes, full vs "without Comment"):** POJ-104 +3.47; BigCloneBench +0.3;
  CosQA +2.2; AdvTest +0.6; CSN +1.8; (summarization/generation values truncated in extraction).
- **Cost:** training 8 days on 64 V100 (per earlier extraction); flattening the AST would cause
  **70 % longer input**.

---

## 38. GraphCodeBERT (`GuoGraphCodeBERT2021`) — ICLR 2021

- **L8 / O1 / N1 / I8 / T10 / P1 / G1 / TC0 / M2.**
- **L8** — lexical (code tokens) + structural (data-flow variable nodes).
- **I8** — hybrid in-context, parametric and attention-fusion integration.
- **TC0** — evolution not discussed.
- **Delta (Ablation = Yes, removing data-flow entirely):** **overall MRR −2.0 %**.
- **Cost:** pre-training 83 h on 2 DGX-2 machines; indexing n/s;
  **token overhead: variable nodes constitute 5–20 % of tokens vs raw code, capped at 128 variable
  nodes**; sequences max 512.

---

## 39. FT2Ra (`GuoFT2Ra2024`) — ISSTA 2024

- **L1 / O1 / N1 / I5 / T1 / P2 / G1 / TC1 / M2.**
- **I5** — iterative logit recalibration (operates at the **output layer**, not the prompt).
- **TC1** — static datastore.
- **Delta (Ablation = Yes, same model, Original vs +FT2Ra):**
  Accuracy CodeGPT 73.19 % vs 55.46 % → **+17.73**; UniXcoder 74.22 % vs 54.07 % → **+20.15**;
  EM CodeGPT 24.35 % vs 4.19 % → **+20.16**; ES CodeGPT 67.90 % vs 51.71 % → **+16.19**;
  EM UniXcoder 26.32 % vs 1.63 % → **+24.69**; ES UniXcoder 70.11 % vs 50.54 % → **+19.57**.
- **Cost:** indexing n/s; **latency 0.0271 s/token (CodeGPT), 0.0214 s/token (UniXcoder)**;
  **token overhead: none in the context window** (output-layer operation).

---

## 40. REPOEXEC / DepIT (`Hai2025`) — Findings of NAACL 2025

- **L5 / O5 / N5 / I6 / T1 / P2 / G3 / TC1 / M3.**
- **I6** — hybrid in-context, iterative and parametric integration (LoRA fine-tuning + context).
- **TC1** — static dependency mapping.
- **Delta (Ablation = Yes, two mechanisms):**
  - **Multi-round debugging (Round 3 vs Round 0)**: GPT-3.5 pass@1 41.97 % vs 27.04 % → **+14.93**,
    DIR 70.67 % vs 63.65 % → +7.02;
    WizardCoder pass@1 42.54 % vs 34.37 % → **+8.17**, DIR +7.09;
    **CodeLlama-13b-Python pass@1 39.44 % vs 39.44 % → 0 %** ← **NULL**
  - **Instruction tuning (DepIT vs pre-trained base)**: Phi-2 pass@1 20.20 % vs 19.04 % → **+1.16**,
    DIR 61.66 % vs 48.22 % → **+13.44**; StarCoder pass@1 +1.35, DIR **+11.13**;
    StarCoder2 pass@1 +0.68, DIR +9.19; CodeLlama-13b-Python pass@1 **+0.20**, DIR +6.63.
- **Cost:** indexing n/s; fine-tuning 5 epochs with LoRA over **154 818 functions**;
  latency n/s; **token overhead: Full 362.92 / Medium 253.05 / Small 179.66 average prompt tokens**.

---
