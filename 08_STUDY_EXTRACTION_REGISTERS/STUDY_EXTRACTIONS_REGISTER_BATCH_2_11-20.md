# STUDY EXTRACTION REGISTER — BATCH 2 (studies 11–20 of 130)

All values transcribed from the supplied extraction files. Parser-verified: 9/9 labels per file.

---

## BATCH-2 REGISTER TABLE

| # | Study | Bib key | L | O | N | I | T | P | G | TC | M | Ablation | Benchmark |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 11 | LOCALIZEAGENT | `Batole2025` | L10 | O4 | N6 | I1 | T13 | P4 | G2 | TC0 | M2 | **Yes** | not stated in extraction |
| 12 | COCOGEN | `Bi2024` | L1 | O5 | N3 | I2 | T1 | P2 | G1 | TC1 | M3 | **Yes** | Project Runnable split (GPT-3.5-Turbo / Code Llama 13B); CrossCodeEval |
| 13 | RepairAgent | `Bouzenia2025` | L10 | O4 | N4 | I2 | T14 | P3 | G3 | TC2 | M3 | **Yes** | not stated in extraction |
| 14 | Code Search Is All You Need | `ChenCodeSearch2024` | L1 | O6 | N1 | I1 | T1 | P1 | G1 | TC1 | M2 | **Yes** | CodeMatcher (10.5M Java methods); PyTorrent (>2M methods) |
| 15 | SWE-Exp | `ChenSWEExp2025` | L10 | O6 | N4 | I2 | T2 | P3 | G2 | TC1 | M3 | **Yes** | SWE-bench (SWE-Search backbone) |
| 16 | ChatUniTest | `ChenChatUniTest2024` | L12 | O5 | N5 | I11 | T6 | P2 | G1 | TC1 | M3 | **Yes** | 5 projects (Cli, Csv, Ecommerce, Binance, …); baseline TestSpark |
| 17 | LOCAGENT | `ChenLocAgent2025` | L6 | O5 | N4 | I6 | T13 | P3 | G3 | TC0 | M3 | **Yes** | not stated in extraction |
| 18 | DRACO | `ChengDataflow2024` | L6 | O3 | N2 | I1 | T1 | P1 | G1 | TC1 | M2 | **Yes** | CrossCodeEval; ReccEval |
| 19 | APIKB / internal-API inference | `Deng2025` | L4 | O6 | N3 | I1 | T1 | P2 | G3 | TC2 | M2 | **Yes** | ProjBench Python |
| 20 | HierSumm | `Dhulshette2025` | L7 | O12 | N2 | I1 | T7 | P1 | G2 | TC0 | M2 | **Yes** | not stated in extraction (Llama-3 / Llama-3.2 backbones) |

---

## 11. LOCALIZEAGENT (`Batole2025`) — ICSE 2025

- **L10** — hybrid lexical-structural-execution-distilled (code + analysis artifacts + LLM summaries).
- **O4** — hierarchical file system (project snapshot).
- **N6** — decomposed plan-based retrieval: the Planning Agent invokes a Design Issue Analysis
  Agent, a Program Analysis Agent, and a Context-aware Prompt Building Agent in a **predetermined
  sequence**; issue type determines which summaries are retrieved (Variable Usage/Call Relationships,
  Fan-in/Fan-out/Class Coupling).
- **I1** — stateless in-context injection; each stage consumes its input context via a prompt.
- **T13** — multi-scenario repository-level code localization.
- **G2** — natural-language summaries of code metrics/dependencies; explicitly avoids full ASTs/PDGs
  to reduce input load. **TC0** — no evolution mechanism; static snapshots at historical refactorings.
  **M2** — semantic only, no trajectory log.
- **P4** — multi-stage sequential pipeline: Design Issue Analysis → Program Analysis → Prompt
  Building → Localization → Ranking.
  **Consistency:** consistent with N6 + I1.
- **Delta (Ablation = Yes, same GPT-4o for LOCALIZEAGENT and the naive-prompt Baseline-LLM),**
  EM@1/EM@5/EM@10 over 8 refactoring types:

  | Refactoring | EM@1 Δ | EM@5 Δ | EM@10 Δ |
  |---|---|---|---|
  | Complexity | +17.8 | +16.8 | +11.9 |
  | Information Hiding | **+23.4** | +12.5 | +9.1 |
  | Modularity | +16.5 | +19.2 | +13.7 |
  | Parameterize Variable | **+13.5** | +16.3 | +8.1 |
  | Inline Method | +15.2 | +16.9 | +11.7 |
  | Inline Variable | +16.4 | +6.2 | **+4.1** |
  | Move Method | +16.2 | +23.3 | +15.2 |

  Paper also reports relative EM@1 gains of 166 % / 138 % / 206 % for complexity / information
  hiding / modularity.
- **Cost:** indexing n/s; **latency 1.49–1.93 s per query (GPT-4o, avg over 37 codebases)**;
  **≈ $0.40–$0.60 for 37 samples**; token n/s (the paper does not state the token cost of the NL
  summaries).

---

## 12. COCOGEN (`Bi2024`) — Findings of ACL 2024

- **L1** — raw project-level code context (classes, functions, variables).
- **O5** — hybrid structured dependency graph + lexical snippet corpus (project DB).
- **N3** — reactive/iterative retrieval: compile generated code → identify context-related errors →
  retrieve related context → repeat until no error.
- **I2** — episodic/stateful: the iterative loop retains the last solution and error details.
- **T1** — context-aware code completion. **Benchmarks:** Project Runnable split, CrossCodeEval.
- **G1 / TC1 / M3** — granular context entries; offline project DB (static); semantic DB + last
  solution/error details.
- **P2** — reactive loop driven by compiler feedback (not agentic).
  **Consistency:** consistent with N3 + I2.
- **Delta (Ablation = Yes, same model):**
  - Project Runnable, GPT-3.5-Turbo: Pass@1 21.30 vs 9.57 → **+11.73**;
    Pass@5 36.73 vs 12.08 → **+24.65**; Pass@10 39.13 vs 13.04 → **+26.09**
  - Project Runnable, Code Llama 13B: Pass@1 13.04 vs 5.22 → +7.82;
    Pass@5 28.04 vs 8.70 → +19.34; Pass@10 34.78 vs 13.04 → +21.74
  - CrossCodeEval, GPT-3.5-Turbo: C-EM 9.08 vs 1.91 → **+7.17**; C-ES 55.31 vs 50.51 → +4.80;
    I-EM 14.11 vs 3.60 → **+10.51**; I-F1 42.34 vs 32.27 → +10.07
- **Cost:** indexing n/s; **latency 1.27 s average per test case** for static analysis + structural
  query; token n/s (retrieves "at most 5 entries" per query).

---

## 13. RepairAgent (`Bouzenia2025`) — ICSE 2025

- **L10** — lexical (code snippets) + structural (summarized tool output) + execution (test reports).
- **O4** — hierarchical file system.
- **N4** — proactive agentic exploration through **14 repair-related tools**; the LLM autonomously
  plans and invokes tools.
- **I2** — dynamic prompt as episodic memory: a "Last executed command and result" section acts as a
  trajectory log; a "Gathered Information" section accumulates code snippets, search results and
  test reports (semantic store).
- **T14** — automated program repair. **G3 / TC2 / M3.**
  TC2: the Middleware "updates all dynamic sections of the prompt for the next cycle" after each
  tool invocation.
- **P3** — agentic feedback loop. **Consistency:** consistent with N4 + I2.
- **Delta (Ablation = Yes, same GPT-3.5):** correct fixes 6 → 21 (**+15**); plausible fixes 9 → 23
  (**+14**) vs a single-cycle memory variant.
- **Cost:** **≈ 270k tokens per bug**; **median 920 s per bug**; **35 tool invocations per bug**,
  ≈ 7 714 tokens per invocation.

---

## 14. Code Search Is All You Need (`ChenCodeSearch2024`) — ICSE 2024

- **L1 / O6 / N1 / I1 / T1 / P1 / G1 / TC1 / M2.**
- **O6** — hybrid sparse+dense retrieval over CodeMatcher (10.5M Java methods) and PyTorrent
  (>2M methods), with four retrievers compared.
- **TC1** — explicit: indexing "only need[s] to be done once in actual usage".
- **P1** — Retriever → Formulator → Generator.
- **Delta (Ablation = Yes, "Ori." without retrieval vs retrieval-augmented):**
  BLEU-4 code generation Python (ChatGPT) 24.7 % vs 10.7 % → **+14.0** (relative **+130.8 %**);
  CodeBLEU 33.7 % vs 23.6 % → **+10.1** (relative +42.8 %);
  BLEU-4 code completion Python (Tr-XL) 28.3 % vs 18.4 % → **+9.9** (relative +53.8 %);
  Edit Similarity 52.5 % vs 45.1 % → **+7.4**;
  Overall Accuracy token completion (CodeGPT) 65.8 % vs 60.6 % → **+5.2**;
  Identifier Accuracy 51.4 % vs 43.3 % → **+8.1**.
- **Cost (fully reported — rare):**
  **Indexing time:** Lucene 3 m 5 s; ReACC-retriever 5 h 45 m 26 s; CodeBERT 5 h 36 m 14 s;
  Sentence-BERT 55 m 5 s (all on PyTorrent).
  **Latency:** Lucene 0.02 s/query; ReACC 0.03 s; CodeBERT 0.03 s; Sentence-BERT 0.02 s.
  Token overhead n/s.

---

## 15. SWE-Exp (`ChenSWEExp2025`)

- **L10 / O6 / N4 / I2 / T2 / P3 / G2 / TC1 / M3.**
- **G2** — "experience" = abstract **Perspectives** + **Modifications**, explicitly chosen to avoid
  the token cost/noise of "raw trajectories".
- **TC1** — offline experience extraction + indexing before inference; no update mechanism.
- **M3** — `<history>` episodic trajectory + multi-faceted **Experience Bank** semantic store.
- **P3** — dual-agent (Instructor = strategic planner; Assistant = low-level executor).
  **Consistency:** consistent with N4 + I2.
- **Delta (Ablation = Yes, same backbone):**
  Pass@1 DeepSeek-V3-0324 42.0 % vs SWE-Search 35.4 % → **+6.6**;
  Pass@1 Claude-4 Sonnet 73.0 % vs 70.8 % → **+2.2**;
  **internal ablation removing experience extraction: 42.0 % vs 36.0 % → +6.0**
  (paper: *"Removing the experience extraction process … results in the largest single-component
  performance drop (-6.0%)"*).
- **Cost:** indexing n/s; **wall time 15 min 49 s per issue vs 12 min 37 s baseline
  (+37.5 s retrieval/rerank overhead)**;
  **tokens 203.3K vs 189.1K → +14.2K per issue**.

---

## 16. ChatUniTest (`ChenChatUniTest2024`) — FSE Companion 2024

- **L12 / O5 / N5 / I11 / T6 / P2 / G1 / TC1 / M3.**
- **I11** — hybrid in-context, iterative and parametric integration.
- **TC1** — preparation phase, static.
- **P2** — reactive loop: generation–validation–repair.
- **Delta (Ablation = Yes, same gpt-3.5-turbo-0613 vs TestSpark):**
  - **Overall line coverage 59.6 % vs 42.1 % → +17.5**
  - **Cli 70.9 % vs 78.4 % → −7.5**  ← **NEGATIVE RESULT**
  - **Csv 73.3 % vs 0 % (baseline failed) → +73.3** (baseline prompt exceeded the token limit)
  - **Ecommerce 26.7 % vs 36.7 % → −10.0**  ← **NEGATIVE RESULT**
  - **Binance 49.2 % vs 29.7 % → +19.5**
- **Cost:** indexing n/s; latency n/s; token n/s.

---

## 17. LOCAGENT (`ChenLocAgent2025`) — ACL 2025

- **L6 / O5 / N4 / I6 / T13 / P3 / G3 / TC0 / M3.**
- **G3** — code snippets returned in three detail levels: **fold / preview / full code**.
- **TC0** — the paper criticises dense retrieval for "continuously updating vector
  representations" but describes no update mechanism for its own index.
- **M3** — "directed heterogeneous graph" + "Sparse Hierarchical Entity Indexing" (semantic) and a
  **Tools Event Log** + CoT agent planning (episodic).
- **I6** — hybrid in-context, iterative and parametric integration (fine-tuned Qwen-2.5-7B).
- **P3** — agentic feedback loop, 6–9 interaction rounds.
  **Consistency:** consistent with N4 + I6.
- **Delta (Ablation = Yes, same Qwen-2.5-7B(ft), Table 6):**
  File Acc@5: 88.32 % vs w/o TraverseGraph 86.13 % → **+2.19**;
  vs **w/o SearchEntity 68.98 % → +19.34**; vs w/o BM25 index 75.18 % → **+13.14**.
  Module Acc@10: 82.85 % vs 78.47 % → +4.38; vs w/o SearchEntity 61.31 % → **+21.54**.
  Function Acc@10: 71.53 % vs 66.06 % → +5.47; vs w/o SearchEntity 53.28 % → **+18.25**.
- **Cost:** **indexing "a few seconds per codebase"**; latency n/s (6–9 rounds reported);
  token n/s; **cost $0.09 vs $0.66 per example**.

---

## 18. DRACO (`ChengDataflow2024`) — ACL 2024

- **L6 / O3 / N2 / I1 / T1 / P1 / G1 / TC1 / M2.**
- **O3** — relational code graph (repo-specific context graph via extended dataflow analysis).
- **N2** — rule-based traversal: programmatic depth-first search over the context graph.
- **TC1** — offline preprocessing; the authors explicitly list "taking into account the dynamic
  changes of dataflow" and "determining when it is necessary to re-retrieve" as **future work**.
- **P1** — standard RAG framework: indexing → retrieval → generation.
- **Delta (Ablation = Yes, same StarCoder-15.5B, Zero-Shot baseline):**
  - CrossCodeEval: EM 34.67 % vs 8.71 % → **+25.96**; ES 75.83 % vs 62.08 % → +13.75;
    ID.EM 45.63 % vs 16.02 % → **+29.61**; F1 69.93 % vs 47.58 % → +22.35
  - ReccEval: EM 46.49 % vs 12.77 % → **+33.72**; ES 76.80 % vs 58.84 % → +17.96;
    ID.EM 55.98 % vs 20.03 % → **+35.95**; F1 70.32 % vs 38.12 % → **+32.20**
- **Cost (fully reported):** **indexing 54 ms (CrossCodeEval) – 61 ms (ReccEval) per repository**;
  **prompt generation 35–77 ms per query**; **token overhead 50 % of the context window
  (≈ 1 000–4 000 tokens)**.

---

## 19. APIKB — internal-API inference (`Deng2025`) — IEEE TSE 2025

- **L4 / O6 / N3 / I1 / T1 / P2 / G3 / TC2 / M2.**
- **L4** — abstracted/distilled: LLM-generated functional semantic docstrings + synthesized usage
  examples (UE), alongside raw function bodies/signatures.
- **O6** — hybrid sparse+dense API knowledge base with UE embeddings and docstring embeddings;
  k = 8 APIs retrieved; 4096-token context.
- **N3** — reactive: the LLM's **code draft** triggers Usage Example Retrieval + Functional
  Semantic Retrieval before final generation.
- **TC2** — explicit: the KB "requires incremental updates after the initial build".
- **P2** — reactive loop; deterministic programmatic step, not agentic.
  **Consistency:** consistent with N3 + I1.
- **Delta (Ablation = Yes, same DeepSeekCoder-6.7B, vs "Base" without UER+FSR):**
  Code Match EM 32.40 % vs 26.35 % → **+6.05**; Code Match ES 61.16 vs 57.97 → +3.19;
  ID Match EM 40.35 % vs 34.01 % → **+6.34**; ID Match F1 61.27 vs 57.25 → +4.02.
  Also: integrating the components into InFile / RepoFuse / RepoCoder gives **+7.77 code-match EM**
  and **+8.50 ID-match EM** on average.
- **Cost:** **indexing 348.95 s on ProjBench Python** (on "limited hardware resources");
  **latency 4.23 s per query** (+0.33 s, 8.46 %, vs RepoCoder because of the extra draft-generation
  call); token overhead not quantified.

---

## 20. HierSumm (`Dhulshette2025`) — IEEE LLM4Code 2025

- **L7 / O12 / N2 / I1 / T7 / P1 / G2 / TC0 / M2.**
- **L7** — dual-view lexical-distilled: raw code + LLM-generated summaries.
- **O12** — hierarchical JSON summary store ("Summary JSON Files") at segment → file → package level.
- **N2** — rule-based traversal via syntax analysis to decompose files into segments.
- **TC0** — static summary generation; **the authors identify staleness as the motivation but
  describe no update mechanism for their own summaries.**
- **M2** — semantic only; "incorporating agentic models" is future work.
- **P1** — fixed hierarchical chain, "inference-only mode".
  **Consistency:** consistent with N2 + I1.
- **Delta (Ablation = Yes, same Llama-3 / Llama-3.2):**
  Function level (Llama-3): ROUGE-L 0.587 vs 0.26 → **+0.327**; BLEU 17.38 vs 4.36 → **+13.02**;
  BERTScore 0.76 vs 0.65 → +0.11; SS 0.95 vs 0.91 → +0.04;
  Correctness (G-Eval) 0.814 vs 0.752 → +0.062; Conciseness 0.738 vs 0.700 → +0.038;
  Completeness 0.887 vs 0.739 → **+0.148**; Cohesiveness 0.839 vs 0.733 → +0.106.
  File level (Llama-3.2): DS 0.637 vs 0.568 → **+0.069**; Completeness 0.904 vs 0.868 → +0.036;
  **Conciseness 0.662 vs 0.672 → −0.010**  ← **NEGATIVE RESULT**;
  Cohesiveness 0.844 vs 0.832 → +0.012.
  Hierarchical coverage: **function coverage 100 % vs 89 % → +11 %**;
  **variable coverage 100 % vs 76 % → +24 %**.
- **Cost:** indexing/latency/token **all not specified**.

---
