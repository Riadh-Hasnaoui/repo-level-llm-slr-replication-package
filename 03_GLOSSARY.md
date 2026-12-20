# Glossary of classification dimensions

Each primary study is classified along nine single-label dimensions. The definitions below describe what each dimension captures; the full list of codes and their frequencies is in `02_CATEGORY_DICTIONARY.md`, and the per-study labels are in `01_PER_STUDY_CLASSIFICATION.csv`.

## D1 — Information Substrate
What kind of repository information the system extracts or constructs. Pure substrates (L1–L4) use one evidence type — lexical/syntactic code, structural/semantic relations, dynamic/execution evidence, or abstracted/distilled representations. Hybrid substrates (L5–L14) combine two or more of these.

## D2 — Organization and Indexing
How repository information is stored and made retrievable: flat vector spaces, lexical indexes, relational code graphs, hierarchical file systems, hybrid sparse/dense indexes, version-control history, summary stores, and agent-facing memory structures.

## D3 — Context Navigation
How the system locates task-relevant context: one-shot retrieval, deterministic structure-aware traversal, feedback-driven or reactive retrieval, staged/plan-based navigation, adaptive selection, fused retrieval, and agentic or search-policy exploration.

Four aggregate navigation families (non-overlapping, exhaustive):
- **Single-pass retrieval:** N1
- **Structured, staged, and dependency-aware navigation:** N2, N6, N11, N15, N17, N18
- **Feedback, query-enhancement, fusion, refinement, adaptive selection:** N3, N5, N7, N8, N9, N10, N12, N13
- **Agentic and search-policy exploration:** N4, N14, N16

## D4 — Context Integration
How selected context is made usable by the model: stateless in-context injection, stateful/episodic integration, parametric fine-tuning, attention-level fusion, logit recalibration, graph embedding propagation, structured working memory, and hybrid multi-channel integration.

## T — Software-Engineering Task Taxonomy
The functional objective the system targets, across 27 categories (T1–T27). Five aggregate task families (non-overlapping, exhaustive):
- **Generation-centric:** T1, T3, T12, T17, T21
- **Issue resolution, repair, localization, and revision:** T2, T8, T13, T14, T20, T26, T27
- **Comprehension, search, traceability, review, impact analysis:** T4, T7, T9, T11, T15
- **Transformation, refactoring, synchronization, unified engineering:** T5, T10, T16, T19, T22, T23, T25
- **Testing and test-maintenance:** T6, T18, T24

## P — Functional Pipeline
End-to-end workflow control: P1 stateless linear, P2 reactive loop, P3 agentic feedback loop, P4 multi-stage sequential, P5 dual-mode plug-in.

## Memory lenses
- **G — Granularity:** G1 granular (concrete artifacts), G2 abstract (summaries/signatures/distilled), G3 multi-granular.
- **TC — Temporal Consistency:** TC0 not addressed, TC1 static/indexed once, TC2 triggered update, TC3 continuous consistency.
- **M — Semantic vs Episodic:** M0 none reported, M1 episodic-only, M2 semantic-only, M3 hybrid episodic–semantic.
