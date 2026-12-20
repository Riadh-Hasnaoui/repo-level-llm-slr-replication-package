# Benchmark and Language Coverage — per-task mapping and frequency table

Companion to Section 8.2 *Research Gaps*. This file documents the empirical evaluation resources of the corpus: the benchmarks used by each of the 27 task categories (T1–T27), the programming languages of those benchmarks, and the frequency of the most-used public benchmarks.

> **Provenance.** The benchmark lists are transcribed from the deposited `supplementary_benchmark_mapping.csv` (task → evaluation benchmarks, as provided in the corpus extraction); the language coverage is transcribed from the per-system evidence in the study-extraction notes. Nothing is inferred. Where a task reports no specific language, only the benchmark is listed.

---

## 1. Headline coverage figures (manuscript §8.2)

- **66 of the 130** studies use at least one public benchmark.
- **64** rely on private, custom, or not-reported data.
- The two most frequent public benchmarks are **SWE-bench (25 studies)** and **CrossCodeEval (10 studies)**.
- Public benchmarks are Python-centric (SWE-bench, RepoEval, HumanEval) or restricted to four languages (CrossCodeEval: Python, Java, TypeScript, C#), so Rust, Go, and Kotlin are thinly evaluated.

---

## 2. Benchmark maps to the task taxonomy

Each task category uses a characteristic benchmark family. The full per-task benchmark inventory is in `supplementary_benchmark_mapping.csv`; the summary below pairs each task with its representative benchmarks and dominant languages.

| Task | Representative benchmarks | Languages | Family |
|---|---|---|---|
| T1 Context-Aware Code Completion | CrossCodeEval/CCEval; RepoEval; RepoEval-Updated; RepoBench; RepoBench-R; RepoBench-P; CoderEval; DevEval; ReccEval; RepoExec; ProjBench;… | Python, Java, C++, Kotlin, Rust (e.g. PY150/JavaCorpus, RLPG 47 Java repos, RAGvsFT C++, Rahman Kotlin/Python, CATCODER RustEval) | Generation-centric |
| T2 End-to-End Issue Resolution | SWE-bench; SWE-bench Full; SWE-bench Lite; SWE-bench Verified; SWE-bench Common; SWE-bench Live; SWE-bench Lite-S; SWE-bench Java Verifie… | Python (SWE-bench); Java (SWE-bench Java Verified, Defects4J) | Issue resolution, repair, localization, revision |
| T3 Feature Engineering & Repository Evolution | DevEval; RepoExec | Python (DevEval, RepoExec) | Generation-centric |
| T4 Repository-Level Question Answering / Codebase Chat | MSRBot-derived repository-question benchmark; CoSQA; industry-based benchmark with 420 structural questions; custom 10-task user study co… | Python, Java (CoSQA/Java datasets) | Comprehension, search, traceability, review, impact analysis |
| T5 Holistic Code Migration & Refactoring | DCBench; IMCBench; HWBench; CRust-Bench; custom CodePlan package-migration and temporal-edit repositories; custom 20-CPAT benchmark over … | C# / Python (CodePlan); C→Rust (DepTrans); Java→Python (AlphaTrans); Go→Rust (Oxidizer) | Transformation, refactoring, synchronization, unified |
| T6 Dependency-Aware Test Generation | CodaMosa/CM; Pynguin-easy/PY; MuTAP/MT; HITS; EvoMaster; SWT-bench; six open-source projects spanning Python, Java, and Go (Black, Tornad… | Python (CoverUp), Java (ChatUniTest, KTester, RefTest), C++ (CITYWALK), Go (LSPRAG: Cobra, Logrus) | Testing and test-maintenance |
| T7 NL-PL Code Search and Summarization | CodeSearchNet/CSN; CodeXGLUE; CodeNN; CoSQA; CoSQA+; XLCoST; XLCoST-FL; XLCoST-BL; Adv; SO-DS; StaQC; CoNaLa; SQL; Solidity; Modified Cla… | Python, Java (CodeSearchNet); JavaScript, C (CoSrch); seven languages (XLCoST: C++, Java, Python, C#, JS, PHP, C); SQL, Solidity | Comprehension, search, traceability, review, impact analysis |
| T8 Static Analysis-Driven Automated Code Repair | EIS dataset (Team Eagle) | JavaScript, Python, Java (EIS, Team Eagle) | Issue resolution, repair, localization, revision |
| T9 Issue-Commit Linking / Software Traceability Recovery | SMOS; eTour; iTrust; Dronology; ArDoCo; TransArC; Realistic Distribution Setting (RDS), comprising 9,319 issues across 20 open-source pro… | heterogeneous artifacts; Java/requirements corpora (SMOS, eTour, iTrust, Dronology) | Comprehension, search, traceability, review, impact analysis |
| T10 Unified Retrieval-Augmented Multi-Task Coding Assistance | CodeSearchNet; BigCloneBench; Java--C# translation dataset; Tufano et al. code-refinement dataset; CodeSearch; Adv; Concode; CgCSN; CsCSN… | Python, Java (CodeSearchNet, BigCloneBench, Java–C# dataset, PY150, JavaCorpus) | Transformation, refactoring, synchronization, unified |
| T11 Automated Code Review / Review Comment Generation | Real-world mixed open-/closed-source case study involving Mozilla and Ubisoft, evaluated through acceptance and appreciation ratios | mixed open/closed-source (Mozilla, Ubisoft) | Comprehension, search, traceability, review, impact analysis |
| T12 Retrieval-Augmented Code Generation | XLCoST; CONCODE; CoNaLa; HearthStone | seven languages (XLCoST); Python (CONCODE, HumanEval) | Generation-centric |
| T13 Multi-Scenario Repository-Level Code Localization | Defects4J; GrowingBugs; SWE-bench Lite adapted for localization; LOC-BENCH; DNext; refactoring dataset from Aniche et al. (2022); Rath et… | Java (Defects4J, GrowingBugs, DNext); Python (SWE-bench Lite) | Issue resolution, repair, localization, revision |
| T14 Automated Program Repair | Defects4J; GitBug-Java; BUMP; BugsInPy; ManyBugs; TFix; Code Refinement; BFP; Bugs.jar; Bears; QuixBugs | Java (Defects4J, GitBug-Java, ManyBugs, Bugs.jar); Python (BugsInPy, QuixBugs) | Issue resolution, repair, localization, revision |
| T15 Repository-Level Impact Analysis | Alexandria, comprising 4,405 impact-analysis tasks from 25 Java projects | Java (Alexandria, 25 Java projects) | Comprehension, search, traceability, review, impact analysis |
| T16 Unified Repository Comprehension and Reconstruction | SWE-bench Verified; SWE-bench Live Lite; RepoCraft | Python (SWE-bench Verified/Live Lite) | Transformation, refactoring, synchronization, unified |
| T17 Autonomous Repository Generation from Scratch | RepoCraft; SketchEval; HumanEval; MBPP; SoftwareDev | Python (HumanEval, MBPP, SketchEval) | Generation-centric |
| T18 Automated Test Repair | Liu et al. dataset, comprising 136 real-world test-code co-evolution cases from 54 open-source Java projects | Java (Liu et al., 54 Java projects) | Testing and test-maintenance |
| T19 Automated Merge Conflict Resolution | Microsoft Edge semantic merge conflict dataset (August 2020--April 2021); Edge header-file textual merge conflict dataset; Edge Macro tex… | C++ (Microsoft Edge header/macro conflict datasets) | Transformation, refactoring, synchronization, unified |
| T20 General-Purpose Agentic Issue Resolution | SWE-bench Verified; SWE-PolyBench Verified; empirical study on 466 open-source projects | Python (SWE-bench Verified, SWE-PolyBench) | Issue resolution, repair, localization, revision |
| T21 Repository-Level Iterative Code Generation | CodeIF-Bench; CoderEval; CODEAGENTBENCH; HumanEval | Python (CoderEval, CODEAGENTBENCH, HumanEval); multi-language (CodeIF-Bench) | Generation-centric |
| T22 Automated Cross-Artifact Repository Synchronization | Custom benchmark with 20 inconsistency scenarios across Crawl4AI and Unity Catalog | Python (Crawl4AI); C++/Python (Unity Catalog) | Transformation, refactoring, synchronization, unified |
| T23 Unified Repository-Level Software Engineering | USEbench, including SWE-bench Verified, SWT-bench-Lite, REPOCOD-Lite, REPOTEST-Lite; SWE-Bench Verified; SWT-Bench Lite/Verified; Commit-… | Python (SWE-bench-verified); multi-language (SWE-PolyBench) | Transformation, refactoring, synchronization, unified |
| T24 Automated Issue-Reproducing Test Case Generation | SWT-bench-lite | Python (SWT-bench-lite) | Testing and test-maintenance |
| T25 Autonomous Repository-Level Software Refactoring | Eight open-source Apache Java projects: JClouds, Accumulo, systemml, apex-core, skywalking, deltaspike, JMeter, openmeetings | Java (eight Apache Java projects) | Transformation, refactoring, synchronization, unified |
| T26 Project-Level Fault Localization | Defects4J v1.2.0; Defects4J v2.0.0 | Java (Defects4J) | Issue resolution, repair, localization, revision |
| T27 Automated Code Revision | Gerrit; Tufano-2022 datasets | Java (Gerrit, Tufano-2022) | Issue resolution, repair, localization, revision |

---

## 3. Frequency of the most-used public benchmarks

Counted across the corpus (a study may use several). SWE-bench and CrossCodeEval are the two dominant public benchmarks; the counts below are consistent with the §8.2 statement.

| Benchmark | Studies |
|---|---|
| SWE-bench (incl. Lite/Verified/Full/Java Verified) | 25 |
| CrossCodeEval | 10 |
| RepoEval | 9 |
| CodeSearchNet | 8 |
| DevEval | 5 |
| HumanEval (incl. HumanEvalFix) | 5 |
| Defects4J | 5 |
| CoderEval | 4 |
| CoSQA | 4 |
| EvoCodeBench | 3 |
| CodeXGLUE | 3 |

> Counts are recomputable from the per-study `Benchmark` column in `08_STUDY_EXTRACTION_REGISTERS/`, which records the benchmark(s) each individual study uses.

---

## 4. Language coverage

Across the corpus the benchmarks span **Python, Java, JavaScript, TypeScript, C, C++, C#, Go, Rust, PHP, SQL, Solidity, R, and Kotlin**. Python dominates (SWE-bench, RepoEval, HumanEval, CoderEval); Java is the second language (Defects4J, CodeSearchNet-Java, ChatUniTest/KTester/RefTest, Alexandria, Apache refactoring projects); C++ appears in test-generation and merge-conflict benchmarks (CITYWALK, Microsoft Edge); Go and Rust appear mainly in translation and completion work (Oxidizer Go→Rust, DepTrans C→Rust, CATCODER RustEval); Kotlin in code-completion competitions (JetBrains). Rust, Go, and Kotlin remain thinly evaluated, which Section 8.2 states as a research gap.
