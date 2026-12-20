# STUDY EXTRACTION REGISTER — BATCH 1 (10 of 130)

Format of each source file : a structured per-study extraction with
seven sections — (1) Axis 1 Information Substrate, (2) Axis 2 Organization & Indexing,
(3) Axis 3 Context Navigation, (4) Axis 4 Context Integration, (5) SE Task Classification +
Benchmark, (6) LLM Tier Classification, (7) Intra-Paper Delta & Computational Cost (Parts A–D),
(8) Memory Architecture (G / TC / M), (9) Functional Pipeline + Consistency check.

**Every value below is transcribed from the supplied extraction files.**

---

## BATCH-1 REGISTER TABLE

| # | Study | Bib key | L | O | N | I | T | P | G | TC | M | Ablation | Benchmark |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | KG-QA (Synergizing LLMs and KGs) | `AbeduKG2026` | L1 | O3 | N1 | I1 | T4 | P1 | G1 | TC1 | M2 | **Yes** | MSRBot dataset (Abdellatif et al., 2020) |
| 2 | RepoChat | `AbeduRepoChat2025` | L1 | O3 | N1 | I1 | T4 | P1 | G1 | TC1 | M3 | **No** | Custom user study, 10 tasks (from Abdellatif et al.) |
| 3 | Abtahi & Azim (static analysis) | `Abtahi2025` | L3 | O4 | N3 | I1 | T8 | P2 | G1 | TC2 | M2 | **No** | "EIS" dataset (Team Eagle) |
| 4 | ASAP (semantic augmentation) | `AhmedSemantic2024` | L6 | O2 | N1 | I1 | T7 | P1 | G1 | TC1 | M2 | **Yes** | CodeSearchNet, CodeXGLUE |
| 5 | ArtifactSync | `AlorArtifactSync2026` | L6 | O4 | N4 | I1 | T22 | P3 | G3 | TC2 | M0 | **No** | Custom: 20 inconsistency scenarios (Crawl4AI, Unity Catalog) |
| 6 | CoverUp | `AltmayerCoverUp2025` | L12 | O4 | N16 | I2 | T6 | P3 | G3 | TC2 | M3 | **Yes** | CM (CodaMosa), PY (Pynguin-easy), MT (MuTAP) |
| 7 | SWE-Search | `AntoniadesSearch2024` | L10 | O11 | N14 | I2 | T2 | P3 | G1 | TC2 | M3 | **Yes** | SWE-bench Lite |
| 8 | USEagent | `Applis2025` | L12 | O6 | N4 | I12 | T23 | P3 | G1 | TC2 | M3 | **Yes** | USEbench (SWE-bench-verified, SWT-bench-Lite, REPOCOD-Lite, REPOTEST-Lite) |
| 9 | KG-CodeGen | `Athale2025` | L8 | O9 | N11 | I1 | T1 | P1 | G3 | TC1 | M2 | **Yes** | EvoCodeBench |
| 10 | CodePlan | `BairiCodePlan2024` | L12 | O5 | N5 | I10 | T5 | P2 | G3 | TC2 | M3 | **Yes** | Custom (C# package migration + Python temporal edits) |

---

## 1. KG-QA — "Synergizing LLMs and Knowledge Graphs" (`AbeduKG2026`)

- **Venue:** ACM Trans. Softw. Eng. Methodol., 2026. **Authors:** Abedu, Khatoonabadi, Shihab.
- **L1** — Git metadata only: file names, paths, commit messages, issue descriptions, timestamps.
  Quote: *"we limit the knowledge graph modelling to Git metadata and focus on answering
  repository-related questions that are limited to Git metadata"*.
- **O3** — Knowledge graph persisted in **Neo4j**. Quote: *"After the construction of the knowledge
  graph, we store the knowledge graph in a graph database to allow for querying."*
- **N1** — single Cypher query. Quote: *"evaluating the baseline capability of LLMs to generate
  Cypher queries in a single pass."*
- **I1** — stateless in-context injection of schema + query + results + question.
- **T4** — repository-level QA / codebase chat. **Benchmark:** MSRBot dataset.
- **LLM tier:** GPT-4o (primary, Tier 3), Claude 3.5 (Tier 3), Llama3-8B (Tier 2).
- **Delta (Ablation = Yes, same-LLM):**
  - Overall accuracy: 0.82 vs 0.19 (GPT-4o-search-preview) → **+0.63**
  - Level 1: 0.87 vs 0.51 → **+0.36**; Level 2: 0.77 vs 0.08 → **+0.69**;
    Level 3: 0.87 vs 0.06 → **+0.81**
  - Internal CoT ablation: 84 % vs 65 % → **+19 pp**
  - Also outperforms MSRBot (0.70).
  - Note: paper says "average accuracy of 0.82 across 750 evaluation questions"; the MSRBot
    benchmark is described as "150 questions across 10 distinct intents".
- **Cost:** indexing time/compute/size **not specified**; latency **not specified**;
  **user task completion median 2.07 minutes**; token overhead **not specified**.
- **G1** — line-level patch attributes, additions/deletions counts, precise metadata.
- **TC1** — two-step: ingestion (KG Constructor) then interaction; no update mechanism described.
- **M2** — semantic only; "single pass approach", no episodic memory.
- **P1** — fixed one-directional chain; authors explicitly distinguish a possible future "feedback
  component". **Consistency check:** P1 consistent with N1 + I1.

---

## 2. RepoChat (`AbeduRepoChat2025`)

- **Venue:** MSR 2025. **Authors:** Abedu, Menneron, Khatoonabadi, Shihab.
- **L1** — file names, commit info (git/zsh), GitHub GraphQL metadata (descriptions, issues,
  collaborators), SZZ algorithm on commit diffs; metadata entities, not code logic.
- **O3** — knowledge graph of **triple facts** (head, relationship, tail) in **Neo4j**.
- **N1** — one-shot Cypher query per user question.
- **I1** — in-context injection into a Response Prompt Template. **Note:** a **Redis cache** holds
  conversation history, but that history is "added to the prompt", not baked into weights (I3) and
  not an interactive scratchpad (I2).
- **T4** — repository-level QA / codebase chat. **Benchmark:** custom user study, 10 tasks,
  4 participants, project "management-sdk-js".
- **LLM tier:** GPT-4o only → **Tier 3**.
- **Delta (Ablation = No):** absolute only. Accuracy **90 % (36/40)**. Paper notes a prior study
  where standard RAG chatbots failed 83.3 % of the time — **no controlled same-LLM ablation**.
- **Cost:** all four cost fields **not specified**.
- **G1** — triple facts, commit hashes, bug IDs.
- **TC1** — indexed once during Data Ingestion; user study run against that fixed index.
- **M3** — Neo4j semantic graph **plus** Redis conversation history (episodic).
- **P1** — fixed chain; history injected into the static prompt. **Consistency:** consistent with N1 + I1.

---

## 3. Abtahi & Azim — static-analysis-augmented code quality (`Abtahi2025`)

- **Venue:** IEEE/ACM FORGE 2025. Authors: Abtahi, Azim.
- **L3** — SonarQube linter feedback: issue descriptions, types, suggested solutions. Paper notes the
  tools analyze code "without executing it", but the substrate is the tool's diagnostic output.
  Raw source code is also present (L1) as prompt context, but the *augmenting* substrate is L3.
- **O4** — native directory/file tree of the EIS project; results mapped back via file paths/names;
  new directories created per stage ("EIS2", "EIS.Revised").
- **N3** — first revision (GPT-3.5 Turbo) → re-scan of revised folder → 117 remaining bugs →
  second revision (GPT-4o). Manual correction phase "operates in a loop".
- **I1** — stateless; the API "lack[s] of cached data and history of requests and responses"; all
  issues consolidated into a single file and sent in a single API request.
- **T8** — static-analysis-driven automated code repair. **Benchmark:** "EIS" dataset (Team Eagle);
  JavaScript, Python, Java, Docker configuration files.
- **LLM tier:** GPT-3.5 Turbo + GPT-4o → **Tier 3**.
- **Delta (Ablation = No for the representation method):** absolute scores only. Success 100 %
  bugs (EIS2), 100 % vulnerabilities (EIS3), 81.2 % code smells (EIS4). Overall 82.0 % (divided
  approach, 6 232/7 599) vs 71.6 % (comprehensive). Precision 100 %; recall 97 / 98.8 / 92.67 %;
  F1 98.4 / 99.25 / 96.05 %. **A visual RAG ablation exists in Fig. 8 but no numeric values are
  given in the text** → no exact delta computable.
- **Cost:** indexing not specified; **latency: < 3 h for 7 500+ issues**; **cost < $35**;
  token overhead not specified.
- **G1** — line-level issue identification, file-level full-code transmission.
- **TC2** — re-scan of the modified folder triggers the next update (117 remaining bugs; issues
  reduced to 4 340).
- **M2** — semantic only (SonarQube data + RAG documentation); explicitly no request/response history.
- **P2** — reactive loop triggered by automated SonarQube re-scan; not agentic.
  **Consistency:** consistent with N3 + I1.

---

## 4. ASAP — Automatic Semantic Augmentation (`AhmedSemantic2024`)

- **Venue:** ICSE 2024. Authors: Ahmed, Pai, Devanbu, Barr.
- **L6** — raw source code, repository names, file paths, **AST identifier tags** + **Data Flow Graph**.
- **O2** — **BM25** over a "pool of samples" of code-comment pairs.
- **N1** — single BM25 query → top-k (typically 3) exemplars.
- **I1** — prompt = `e_1 || e_2 || e_3 || C_in || ap_in`; explicitly stateless, "the actual model
  parameters remain unchanged" (≠ I3), single API call (≠ I2).
- **T7** — NL–PL code search and summarization. **Benchmark:** CodeSearchNet, CodeXGLUE.
- **LLM tier:** code-davinci-002 (175 B, primary), text-davinci-003, GPT-3.5-turbo → **Tier 3**.
  CodeBERT/CodeT5/PLBART are Tier 1 **baselines only**.
- **Delta (Ablation = Yes, same model code-davinci-002):**
  BLEU-CN overall 25.32 vs 22.66 → **+2.66**; Java 25.41 vs 22.87 → +2.54;
  Python 24.26 vs 21.78 → +2.48; **ROUGE-L +2.30**; **METEOR +1.53**;
  **completion EM +1.04 pp**; **ES +2.71**.
- **Cost:** indexing/latency/token **not specified** in the visible extraction.
- **G1** — function-level exemplars, AST tags, DFG.
- **TC1** — static exemplar pool.
- **M2** — semantic sample pool only.
- **P1** — fixed workflow. **Consistency:** consistent with N1 + I1.

---

## 5. ArtifactSync (`AlorArtifactSync2026`)

- **Venue:** ICSE-Companion 2026. Authors: Alor, Tardivo, Khatoonabadi, Shihab.
- **L6 (Hybrid Lexical-Structural Substrate)** — Lexical level: repository file tree, README text,
  commit diffs, and (on demand) full file contents / complete source code. Structural level:
  file "overviews" containing **function signatures, class definitions, and structural information**.
  The paper explicitly rules out L3 (*"traditional CI pipelines … cannot identify missing artifacts
  or semantic inconsistencies"*) and L4 (*"it does not extract distilled signals from the source
  code as its primary raw input; rather, it provides the LLM with the raw lexical and structural
  signals so the LLM can perform the reasoning itself"*).
  Quote: *"It then gathers essential context including the repository's file tree structure, the
  README content for project understanding, and the commit diff showing what changed."* (Sec. 2.2, p. 2)
- **O4 (Hierarchical File System)** — *"Repository (File System)"* (Fig. 1, p. 2); *"In Phase 1, the
  system […] constructs the repository tree structure, retrieves commit changes via Git commands,
  and extracts project context from the README."* (Sec. 3, p. 3). No external vector store or graph
  database is built; the native file system *is* the index at rest, and it is traversed by
  "hierarchical directory traversal" that prunes the search space.
- **N4** — LLM guides traversal: *"it decides what to open next, what to skip, and how much to
  read"*. The LLM may request **file overview → full file contents → subdirectory analysis**,
  a "just-in-time" provisioning driven by its own assessment of uncertainty.
- **I1** — stateless in-context injection (explicitly stated in the consistency check).
- **T22** — automated cross-artifact repository synchronization. **Benchmark:** custom, 20
  inconsistency scenarios across **Crawl4AI** and **Unity Catalog**.
- **LLM tier:** OpenAI / Gemini / Anthropic providers → **Tier 3** (specific version not named).
- **Delta (Ablation = No):** absolute only. Impact identification 10/10 on both repos;
  recommendation 10/10 (Crawl4AI) and 8/10 (Unity Catalog); fix generation 10/10 and 8/10.
  Stress test (20 combined changes): impact 80 % (16/20), recommendation 75 % (15/20),
  fix generation **65 % (13/20)**.
- **Cost:** all four fields **not specified**.
- **G3** — progressive resolution name → overview → full content; file overviews expose
  signatures/classes; full file contents on demand.
- **TC2** — fresh context preparation per target commit; *"treats each commit independently,
  analyzing the repository from scratch"*.
- **M0** — *"we plan to introduce a memory to ArtifactSync… Currently, our tool treats each commit
  independently"*.
- **P3** — LLM-driven iterative refinement over an "Unsure" list.
  **Consistency:** consistent with N4; **deviates from the typical P3 profile by using I1**.

---

## 6. CoverUp (`AltmayerCoverUp2025`)

- **Venue:** Proc. ACM Softw. Eng. 2(FSE), 2025. Authors: Altmayer Pizzorno, Berger.
- **L12** — lexical (raw code + AST), structural (static analysis, absolute import statements,
  `get_info` tool), execution (line/branch **coverage matrices**, runtime errors and tracebacks).
- **O4** — native Python package file system; ASTs parsed on demand.
- **N16** — hybrid: rule-based (AST segmentation of uncovered lines) + proactive (`get_info` tool
  driven by the LLM) + reactive (test failures / stagnant coverage trigger new retrieval).
- **I2** — rolling chat history: *"appending the LLM's response and a new prompt to the previous
  messages"*.
- **T6** — dependency-aware test generation. **Benchmarks:** CM (CodaMosa), PY (Pynguin-easy),
  MT (MuTAP). CM suite = 35 open-source projects, ~100k lines.
- **LLM tier:** gpt-4o-2024-05-13 (primary), GPT-4 / GPT-4 Turbo → **Tier 3**;
  OpenAI Codex baseline → **Tier 1**.
- **Delta (Ablation = Yes, same GPT-4o, "CoverUp (ablated)"):**
  - Overall line coverage 63.8 % vs 38.8 % → **+25.0 %**
  - Overall branch coverage 49.2 % vs 19.0 % → **+30.2 %**
  - Overall line+branch 60.3 % vs 34.0 % → **+26.3 %**
  - **Median per-module line 82.4 % vs 43.8 % → +38.6 %**
  - **Median per-module branch 66.7 % vs 7.3 % → +59.4 %**
  - **Median per-module line+branch 79.6 % vs 38.5 % → +41.1 %** (2.06× improvement)
- **Cost:** indexing n/s; **latency "several seconds" per prompt, 500× speedup via async,
  CM suite in 4.0 hours**; **tokens ≈ 2 024 per call** (28 690 prompts, 58 081 908 prompt tokens);
  ablated ≈ 380 tokens/call (3 501 827 / 9 224) → **≈ +1 644 tokens overhead per call**, ≈ 5.3× more.
- **G3** — code segments (function/method) + abbreviated class/module views via `get_info`.
- **TC2** — coverage re-measurement after each generated test triggers the update.
- **M3** — rolling chat (episodic) + `get_info` semantic access to the codebase.
- **P3** — LLM drives context discovery via `get_info`; reactive coverage feedback.
  **Consistency:** fully consistent with N16 + I2.

---

## 7. SWE-Search (`AntoniadesSearch2024`)

- **Venue:** ICLR 2024. Authors: Antoniades et al.
- **L10** — lexical (raw code, git diff), structural (**spans**: imports/class/function),
  execution (test execution PASS/FAIL), distilled (pseudo-code plans, natural-language
  "hindsight feedback").
- **O11** — **native Git version control**: each state references a commit; the diff from the
  initial commit is retained; backtracking by state ID.
- **N14** — **Monte Carlo Tree Search** with modified **UCT** selection, proactive expansion by
  the Action Agent, iterative backtracking, reactive refinement via the Value Agent.
- **I2** — stateful episodic memory delivered in a `<history>` XML tag (state transitions, actions,
  changed code, diff, test results, reasoning) + `<file_context>`; reset to the node's lineage on
  backtracking.
- **T2** — end-to-end issue resolution (bug fixing). **Benchmark:** SWE-bench Lite.
- **LLM tier:** GPT-4o, GPT-4o-mini, Qwen2.5-72B-Instruct (72 B), DeepSeek-V2.5,
  Llama-3.1-70B-Instruct (70 B) → **Tier 3**. Secondary reward-calibration study used
  Llama-3-8B and DeepSeek-Coder-33B (**Tier 2**).
- **Delta (Ablation = Yes, same-LLM vs compute-matched Moatless-Adapted):**
  Pass@1 — GPT-4o 31.0 vs 25.7 → **+5.3**; GPT-4o-mini 17.0 vs 13.0 → +4.0;
  Qwen2.5-72B 24.7 vs 18.0 → **+6.7**; DeepSeek-V2.5 21.0 vs 16.3 → +4.7;
  Llama-3.1-70B 17.7 vs 13.6 → +4.1.
  Pass@5 — GPT-4o-mini 22.3 vs 17.0 → +5.3; Qwen 25.7 vs 22.3 → +3.4;
  DeepSeek 23.3 vs 22.0 → +1.3; Llama 22.3 vs 21.7 → **+0.6**.
  **Mean relative improvement in Pass@1 = +23 %** (Table 1).
- **Cost:** indexing n/s; latency n/s; token n/s; **total inference cost for the 300 benchmark
  instances: GPT-4o $576.00 vs baseline $40.86**; search capped at **100 iterations**,
  **3 expansions per node**.
- **G1** — files split into spans (section/class/function) with span IDs.
- **TC2** — a new commit is created on each edit; state = commit + diff.
- **M3** — `<history>` (episodic) + `<file_context>` (semantic).
- **P3** — LLM-driven action selection + Value Agent hindsight.
  **Consistency:** fully consistent with N14 + I2.

---

## 8. USEagent (`Applis2025`)

- **Venue:** ICSE 2026. Authors: Applis, Zhang, Liang, Jiang, Tan, Roychoudhury.
- **L12** — lexical (diff store DS with "all the generated diff contents"), structural (code/test
  locations L_c, L_t — "program methods and classes"), execution (R_exec: test execution
  information and results against candidate patches).
- **O6** — **hybrid sparse + dense**: dense vector database for project documentation
  (long-term memory, RAG); sparse symbol-based indexing via project structure-aware tools
  (`search_method_in_class`, `search_func`) over containerized file system.
- **N4** — Meta-Agent ReAct-style loop; on-the-fly workflow composition; actions
  `CodeRetrieval`, `TestRetrieval`, `EditCode`, `ExecuteTests`, `Reproduction`.
- **I12** — **structured working memory**: task state S = (L_c, L_t, R_exec, DS), "consensus memory"
  read and modified by different actions; plus short-term memory (last action output) and long-term
  memory (vector DB).
- **T23** — unified repository-level software engineering. **Benchmark: USEbench**, a meta-benchmark
  composed of SWE-bench-verified, SWT-bench-Lite, REPOCOD-Lite, REPOTEST-Lite (plus compound tasks:
  incomplete fixes, feature development).
- **LLM tier:** Claude 3.5 Sonnet v2 (primary, Tier 3), DeepSeek-V3 (Tier 3).
- **Delta (Ablation = Yes, same backbone, dynamic Meta-Agent vs predefined static workflows):**
  PASS@1 overall 34.9 % vs 31.9 % → **+3.0**; SWE-Ver 49.6 vs 46.2 → +3.4; SWT 40.6 vs 39.1 → +1.5;
  REPOCOD 8.7 vs 6.5 → +2.2; REPOTEST 25.0 vs 20.0 → **+5.0**; SWETRY 13.0 vs 8.7 → +4.3.
  vs **OpenHands CodeActAgent** (same Claude 3.5 Sonnet v2): 33.3 % vs 26.8 % → **+6.5**.
- **Cost:** indexing n/s; latency n/s but **strong correlation between elapsed time and cost
  (r = 0.89)**; token n/s; **average cost $3.65 (Claude 3.5 Sonnet v2) and $0.55 (DeepSeek-V3)**;
  **EditCode is the main cost driver**.
- **G1** — "relevant code units" = program methods and classes.
- **TC2** — the diff store updates the task state on every action; different diff subsets can be
  applied to test different project versions.
- **M3** — semantic (task state as consensus memory) + episodic (short-term memory of the last
  action and the reasoning trajectory).
- **P3** — Meta-Agent composes workflows on the fly.
  **Consistency:** fully consistent with N4 + I12.

---

## 9. KG-CodeGen (`Athale2025`)

- **Venue:** IEEE (LLM4Code 2025). Authors: Athale, Vaddina.
- **L8** — lexical (ASTs, classes/methods/functions/attributes, docstrings/comments), structural
  (dependencies and usage relationships: "defines class", "has method", "used in"), distilled
  (LLM-generated functional descriptions).
- **O9** — **integrated hybrid graph-vector-lexical** inside one Neo4j: relational code graph (O3)
  + Neo4j full-text indexes (O2) + Neo4j vector indexes (O1).
- **N11** — similarity + dependency: parallel full-text and semantic-similarity seed search (top-k),
  then rule-based **n-hop graph traversal**, then semantic reranker pruning.
- **I1** — stateless prompt injection of the refined sub-graph; explicitly contrasts itself with
  "agentic workflows" (a "promising direction for future research").
- **T1** — context-aware code completion (micro-generation). **Benchmark:** EvoCodeBench.
- **LLM tier:** Claude 3.5 Sonnet (best: pass@1 36.36 %), GPT-4, GPT-4o, GPT-3.5 → **Tier 3**.
- **Delta (Ablation = Yes, same-LLM):** GPT-4 pass@1 32.00 % vs Local File Infilling 20.73 % →
  **+11.27**; vs Local File Completion 17.45 % → **+14.55**; vs Without Context 7.27 % → **+24.73**.
  **GPT-4o 33.45 % vs CodeXGraph 36.02 % → −2.57** (CodeXGraph evaluated on 212/275 samples).
- **Cost:** all four fields **not specified**; paper only says sub-graph retrieval is
  "computationally intensive".
- **G3** — node types V = {File, Class, Method, Function, Attribute, Generated Description};
  raw snippets + LLM descriptions.
- **TC1** — discrete ingestion into Neo4j, then retrieval/generation; no update mechanism.
- **M2** — semantic only (graph KB).
- **P1** — three unidirectional stages: construct KG → retrieve → generate.
  **Consistency:** consistent with N11 + I1.

---

## 10. CodePlan (`BairiCodePlan2024`)

- **Venue:** Proc. ACM Softw. Eng. 1(FSE), 2024. Authors: Bairi et al.
- **L12** — lexical/syntactic (forest of ASTs, source fragments), structural (dependency graph with
  Calls/CalledBy, Overrides, BaseClassOf/DerivedClassOf), execution/diagnostic (compiler output,
  static-analysis diagnostics, test results from the correctness oracle Θ).
- **O5** — dependency graph D (relational) + raw repository R as lexical fragment source.
- **N5** — hybrid: deterministic "change may-impact analysis" following CalledBy/Overrides,
  plus reactive retrieval seeded by oracle diagnostics.
- **I10** — persistent graph-based plan state G: nodes = edit obligations, edges = dependencies;
  paths linearized into "temporal context" ("Earlier Code Changes", "Causes for Change").
- **T5** — holistic code migration & refactoring (translation). **Benchmark:** custom —
  C# package migration and Python temporal edits; 2–97 inter-dependent files per task; 7
  repositories; includes proprietary C# codebases.
- **LLM tier:** gpt-4-32k (primary, Tier 3), CodeLlama-34B (Tier 2), Coeditor (**Tier X**,
  unclassifiable). Primary tier **Tier 3**.
- **Delta (Ablation = Yes, same GPT-4, identical contextualization, vs Build-Repair /
  Pyright-Repair baselines):**
  - **Validity checks 5/7 vs 0/7 → +5 repositories**
  - Int-1 Logging: matched blocks 151 vs 82 → **+69**; missed 0 vs 69 → −69;
    spurious 0 vs 13 → −13; DiffBLEU 0.99 vs 0.81 → +0.18;
    **Levenshtein 60 vs 6465 → −6405**
  - Int-2 Logging: matched blocks 438 vs 337 → +101; DiffBLEU 0.99 vs 0.66 → +0.33
  - T-3 Python: matched blocks 11 vs 1 → +10; DiffBLEU 0.94 vs 0.53 → +0.41
- **Cost:** indexing n/s (analysis described as "lightweight and deployable"); latency n/s;
  **≈ 1 575 prompt tokens per call** (710 100 tokens / 451 calls; Int-1 2 319/call;
  Int-2 1 394/call).
- **G3** — full code of the target block B + "sketched"/declaration-only surroundings.
- **TC2** — dependency graph updated on each code change; oracle triggers the next iteration.
- **M3** — dependency graph (semantic) + plan graph with causal change history (episodic).
- **P2** — outer loop driven by the correctness oracle; symbolic components, not agentic tool calls.
  **Consistency:** fully consistent with N5 + I10.

---
