# STUDY EXTRACTION REGISTER — BATCH 8 (studies 71–80 of 130)

All values transcribed from the supplied extraction files. Parser-verified: 9/9 labels per file.

---

## BATCH-8 REGISTER TABLE

| # | Study | Bib key | L | O | N | I | T | P | G | TC | M | Ablation | Benchmark |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 71 | Context Engineering for AI Agents | `Mohsenimofidi2026` | L10 | O11 | N4 | I2 | T20 | P3 | G2 | TC2 | M3 | **No** | 10 000 popular GitHub repositories (empirical) |
| 72 | Issue2Test | `NashidIssue2Test2026` | L10 | O4 | N16 | I13 | T24 | P2 | G3 | TC0 | M3 | **Yes** | F→P rate over real issues |
| 73 | SpareCodeSearch | `Nguyen2025` | L1 | O2 | N8 | I1 | T1 | P1 | G1 | TC2 | M2 | **No** | Kotlin + Python revision corpora |
| 74 | RevMate | `Olewicki2026` | L7 | O1 | N7 | I2 | T11 | **P4** | G1 | TC0 | M3 | **No** | Mozilla + Ubisoft six-week deployment |
| 75 | MicroLoc / microservice localization | `Oskooei2025` | L7 | O12 | N15 | I1 | T13 | **P4** | G2 | TC2 | M2 | **Yes** | DNext (46 repositories, 1.1M LOC) |
| 76 | RefAgent | `OueslatiRefAgent2026` | L10 | O4 | N16 | I13 | T25 | P3 | G3 | TC2 | M3 | **Yes** | refactoring benchmark (GPT-4o / StarCoder2 / DeepSeek-Coder) |
| 77 | RepoGraph | `OuyangRepoGraph2025` | L6 | O3 | N5 | I1 | T2 | **P5** | G3 | TC1 | M3 | **Yes** | SWE-bench Lite; CrossCodeEval |
| 78 | SWE-Gym | `PanSWEGym2025` | L14 | O4 | N16 | I6 | T2 | P3 | G1 | TC2 | **M1** | **Yes** | SWE-bench Verified; SWE-bench Lite |
| 79 | SAINT | `PanSAINT2025` | L10 | O10 | N4 | I2 | T6 | P3 | G3 | TC1 | M3 | **Yes** | Granite-8B, component ablation (Table 5) |
| 80 | Prometheus | `PanPrometheus2026` | L6 | O3 | N13 | I12 | T20 | P3 | G1 | **TC3** | M3 | **Yes** | SWE-bench Verified (500 instances) |

---

## 71. Context Engineering for AI Agents (`Mohsenimofidi2026`) — MSR 2026

- **L10 / O11 / N4 / I2 / T20 / P3 / G2 / TC2 / M3.**
- **O11** — native version control repository history.
- **G2** — AI context files (`AGENTS.md`, `CLAUDE.md`, `.cursorrules`, `GEMINI.md`) as high-level
  distillations of project norms and architecture.
- **Delta (Ablation = No — this is a descriptive empirical study, not a performance evaluation):**
  - **Adoption rate: 5 % (466 of 10 000 repositories)** have adopted at least one context-file format
  - Average context-file length: **Copilot Instructions 310 lines** (SD 127) ·
    **CLAUDE.md 287** (SD 112) · **AGENTS.md 142** (SD **231** — highest variation) ·
    **GEMINI.md 106** (SD 65)
- **Cost:** all fields n/s.
- **Relevance — direct empirical evidence on industrial/practitioner context
  engineering.** It measures, on 10 000 repositories, how widely developers
  hand-author repository-level context for LLM agents.

---

## 72. Issue2Test (`NashidIssue2Test2026`) — 2026

- **L10 / O4 / N16 / I13 / T24 / P2 / G3 / TC0 / M3.**
- **G3** — hierarchical tree of directory names and paths (abstract) → raw source and test snippets
  (granular).
- **Delta (Ablation = Yes, GPT-4o-mini):**
  **F→P rate (all issues) 30.4 % vs ZeroShot 5.8 % → +24.6**;
  vs ZeroShotPlus 10.1 % → **+20.3**. Resolves 84 issues; outperforms Auto-TDD.
- **Cost:** indexing n/s (recursive traversal builds the tree, no duration reported); latency n/s;
  **token overhead 471.73 K per issue** (mean 446.09 K input + 25.64 K output; median input 303.46 K,
  median output 7.92 K) — the authors attribute this to the repetitive iterative-refinement loop.

---

## 73. SpareCodeSearch (`Nguyen2025`) — IEEE 2025

- **L1 / O2 / N8 / I1 / T1 / P1 / G1 / TC2 / M2.**
- **O2** — inverted lexical index (Zoekt shards, keyword-based).
- **N8** — iterative query fallback strategy.
- **TC2** — revision-aligned index shards (re-indexed per commit).
- **Delta (Ablation = No — absolute scores only):**
  chRF 0.748 (Kotlin, private), 0.725 (Python, private), 0.7125 (Kotlin, public), 0.6152 (Python, public).
- **Cost (fully reported — and a strong deployability argument):**
  **indexing ≈ 10 minutes per dataset** on a **MacBook M3 Air, 16 GB RAM, Docker with 1 CPU and 8 GB
  RAM**;
  **latency ≈ 2.7 s per completion point (Kotlin; 18 min for 400 revisions) and ≈ 2.9 s (Python;
  12 min for 247 revisions)**, including a 0.2 s timeout per retrieval request;
  index size n/s; token overhead dynamically adjusted.

---

## 74. RevMate (`Olewicki2026`) — 2026

- **L7 / O1 / N7 / I2 / T11 / P4 / G1 / TC0 / M3.**
- **T11** — automated code review and review-comment generation.
- **P4** — multi-stage sequential (RevMate workflow).
- **Delta (Ablation = No — real-world deployment case study, absolute metrics only):**
  - **Acceptance ratio 8.1 % (Mozilla) / 7.2 % (Ubisoft)** on real-world patches
  - **Appreciation ratio 23.0 % (Mozilla) / 28.3 % (Ubisoft)**
  - Revision ratio chunk-level 73.9 % (Ubisoft) **vs 73.2 % for human-written comments**
  - Revision ratio line-level 62.3 % **vs 64.3 % for human-written comments**
  - Comment threads started 23.2 % **vs 33.9 % for human-written comments**
- **Cost:** indexing n/s; **latency 30 s to 1 min 30 per patch**; token overhead n/s (10 few-shot
  examples + retrieved function definitions).

> **Strongest industrial-evidence study in the corpus:** a six-week deployment at
> Mozilla and Ubisoft with a human-written-comment control; two of the three
> comparisons place the LLM assistant *below* human reviewers on revision ratio
> and thread initiation.

---

## 75. Microservice localization (`Oskooei2025`) — ICSE 2026

- **L7 / O12 / N15 / I1 / T13 / P4 / G2 / TC2 / M2.**
- **O12** — hierarchical JSON summary store (hierarchical NL summaries).
- **N15** — two-phase hierarchical top-down search.
- **TC2** — summaries refreshed per update.
- **Delta (Ablation = Yes, same GPT-4.1 for all LLM-based methods):**
  - vs best commercial baselines on raw source code: **Pass@10 0.82 vs GitHub Copilot 0.61 → +0.21**;
    **Recall@10 0.49 vs Cursor 0.49 → +0.00** ← **NULL**; **MRR 0.50 vs Cursor 0.27 → +0.23**
  - Architectural ablation (hierarchical filtering vs flat summary search): Pass@10 0.82 vs 0.67 →
    **+0.15**; Recall@10 0.49 vs 0.31 → **+0.18**; MRR 0.50 vs 0.23 → **+0.27**
    (removing the hierarchy: **−18 % Pass@10, −37 % Recall@10, −54 % MRR**)
- **Cost:** indexing time n/s but **indexing compute ≈ $80 for the DNext dataset (46 repositories,
  1.1M LOC)** — the authors call it "a manageable one-time cost"; latency n/s;
  **token overhead 75 K per query (37 K + 38 K); removing the hierarchy raises it to 108 K (+44 %)**.

---

## 76. RefAgent (`OueslatiRefAgent2026`) — 2026

- **L10 / O4 / N16 / I13 / T25 / P3 / G3 / TC2 / M3.**
- **T25** — autonomous repository-level software refactoring.
- **Delta (Ablation = Yes, multi-agent vs single-agent Pass@1, same backbones, median values):**
  - **GPT-4o**: Unit Test Pass Rate 90.0 % vs 44.5 % → **+45.5**; Compilation 87.0 % vs 48.0 % →
    **+39.0**; Smell Reduction Rate 52.5 % vs 38.1 % → +14.4
  - **StarCoder2**: 85.0 % vs 33.0 % → **+52.0**; Compilation 84.0 % vs 45.0 % → +39.0; SRR +12.5
  - **DeepSeek-Coder**: 90.5 % vs 44.5 % → **+46.0**; Compilation 88.5 % vs 50.0 % → +38.5; SRR +13.0
  - Paper: *"improves the median unit test pass rate by 64.7 % and the median compilation success
    rate by 40.1 %"* vs single-agent approaches.
- **Cost:** all fields n/s; feedback loops capped at **20 iterations**, median pass rates stabilize
  after **12 iterations**; classes run only under **4 096 tokens**, the remainder reserved for
  dependent code and agent instructions.

---

## 77. RepoGraph (`OuyangRepoGraph2025`) — 2025

- **L6 / O3 / N5 / I1 / T2 / P5 / G3 / TC1 / M3.**
- **P5 — Dual-mode plug-in pipeline**: the article's **only P5 study**, and it is the clearest
  possible instance — RepoGraph is applied as a *plug-in* to four existing frameworks (RAG,
  Agentless, AutoCodeRover, SWE-agent), so it embeds in both procedural and agentic hosts.
- **Delta (Ablation = Yes, same backbone, plug-in vs no plug-in):**
  - SWE-bench Lite (GPT-4o + Agentless): Resolve rate 29.67 % vs 27.33 % → **+2.34**;
    correct samples 89 vs 82 → **+7**; patch apply rate 98.00 % vs 97.33 % → +0.67
  - SWE-bench Lite (GPT-4o + SWE-agent): Resolve 20.33 % vs 18.33 % → **+2.00**;
    patch apply rate 90.33 % vs 87.00 % → **+3.33**
  - SWE-bench Lite (GPT-4 + RAG): Resolve 5.33 % vs 2.67 % → +2.66;
    **patch apply rate 47.67 % vs 29.33 % → +18.34**
  - Localization coverage (GPT-4o + Agentless): File-level 74.3 % vs 68.7 % → **+5.6**;
    Function-level 54.0 % vs 51.0 % → +3.0; Line-level 36.7 % vs 34.3 % → +2.4
  - CrossCodeEval (GPT-4o): Code Match EM 28.7 vs 10.5 → **+18.2**; ES +9.3;
    ID-EM 36.0 vs 16.8 → **+19.2**; ID-F1 +13.4
  - Paper headline: *"average relative improvement of 32.8 %"* across frameworks.
- **Cost:** indexing n/s; **graph > 1 000 nodes and 25 000 edges on average** for SWE-bench;
  **latency ~2–3 h for procedural frameworks, up to ~10 h for agent frameworks**;
  **token overhead 2 310.7 (1-hop ego-graph flattened) vs 10 505.3 (2-hop)**; k = 2 reaches an
  average of 54.5 nodes and 89.9 edges.

---

## 78. SWE-Gym (`PanSWEGym2025`) — ICML 2025

- **L14 / O4 / N16 / I6 / T2 / P3 / G1 / TC2 / M1.**
- **L14** — hybrid lexical-structural-execution-distilled.
- **M1 — episodic only**: trajectory of observations and actions, no separate semantic index.
- **Delta (Ablation = Yes, base Qwen-2.5-Coder-Instruct zero-shot vs SWE-Gym fine-tuned):**
  - 32B, SWE-bench Verified: **Resolve rate 20.6 % vs 7.0 % → +13.6**;
    **Empty patch 13.8 % vs 9.5 % → +4.3** ← **the proposed system produces MORE empty patches**;
    **Stuck in loop 23.8 % vs 29.4 % → −5.6** (improvement)
  - 32B, SWE-bench Lite: Resolve 15.3 % vs 3.0 % → **+12.3**;
    **Empty patch 18.1 % vs 27.0 % → −8.9** (improvement);
    **Stuck in loop 18.1 % vs 16.7 % → +1.5** ← **worse** (failure modes move, not disappear)
- **Cost (the largest infrastructure cost reported anywhere in the corpus):**
  **indexing: 200 human annotation hours** on environment setup **and 10 000 CPU core hours** on
  environment validation;
  **index size: 6 TB of pre-built Docker images**;
  **token overhead ≈ 19 000 per successful trajectory** (≈ 19 turns), bounded by a 32 k context
  window.

---

## 79. SAINT (`PanSAINT2025`) — 2025

- **L10 / O10 / N4 / I2 / T6 / P3 / G3 / TC1 / M3.**
- **Delta (Ablation = Yes, Granite-8B, component contributions to coverage, Table 5 — each value is
  the relative improvement contributed by one component):**
  - **Application Coverage (Line)**: Partial ordering (ODG) **+17.1**; IPD extraction +12.0;
    Value constraints +9.0; Repair agent +2.2; Coverage augmentation +0.4
  - **Application Coverage (Branch)**: ODG **+34.2**; Value constraints +33.2; IPD extraction +26.0;
    Coverage augmentation +13.6; Repair agent +8.4
  - **Application Coverage (Database)**: IPD extraction **+35.0**; ODG +14.0; Value constraints +7.2;
    Coverage augmentation +5.2; **Repair agent −1.3** ← **NEGATIVE**
  - **Reachability Coverage (Line)**: ODG **+27.0**; IPD extraction +17.0; Value constraints +15.4;
    Repair agent +5.5; Coverage augmentation +1.9
  - **Reachability Coverage (Branch)**: ODG **+36.6**; Value constraints +31.7; IPD extraction +31.0;
    Coverage augmentation +14.9; Repair agent +12.8
  - **Reachability Coverage (Database)**: IPD extraction **+38.0**; ODG +16.3; Coverage augmentation
    +6.3; Value constraints +5.7; **Repair agent −1.2** ← **NEGATIVE**
- **Cost:** not captured in the visible extraction — to be confirmed.

---

## 80. Prometheus (`PanPrometheus2026`) — Proc. ACM Softw. Eng. 2026

- **L6 / O3 / N13 / I12 / T20 / P3 / G1 / TC3 / M3.**
- **TC3 (Continuous)** — the working memory is maintained continuously across the long-horizon task.
- **Delta (Ablation = Yes, same GPT-5 backbone):**
  - **Issue resolution 70.00 % vs "No Working Memory" 56.00 % → +14.0**;
    **Total inference cost $200.79 vs $367.73 → −$166.94 (−45.4 %)**
    → **the working memory improves accuracy AND reduces cost simultaneously**
  - 74.40 % vs "No Bug Reproduction" 64.00 % → **+10.4**;
    vs "No Multiple Patch Selection" 68.80 % → **+5.6**;
    vs "No Regression Testing" 70.20 % → **+4.2**
  - Context hit rates vs Agentless: File 0.915 vs 0.802 → **+0.113**;
    Class/Function 0.850 vs 0.395 → **+0.455**; **Span 0.807 vs 0.054 → +0.753**
- **Cost:** **indexing 1.99 s per instance** (average over all 500 SWE-bench Verified instances);
  latency n/s; token overhead n/s.

---
