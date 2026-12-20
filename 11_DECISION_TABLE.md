# Design Decision Table — dominant configuration by task family

This file reproduces the design decision table of Section 8.3 *Practical
Implications*, so that the practical guidance is available in machine-readable
form and its counts can be checked against the per-study classifications in
`01_PER_STUDY_CLASSIFICATION.csv`. For each of the five task families it reports
the **dominant** substrate, navigation, workflow, memory, and cost profile
observed in the reviewed studies. Each cell gives the dominant class and the
number of studies (out of the family size) exhibiting it.

> **Provenance.** The five task families and their memberships are defined in
> Section 4 and `02_CATEGORY_DICTIONARY.md` / `06_PUBLISHED_TABLES.md`
> (task-family aggregation). Every count below is recomputable from
> `01_PER_STUDY_CLASSIFICATION.csv` by filtering on the task categories of each
> family and cross-tabulating with the D1 / D3 / P / G·TC·M columns.

---

## 1. The table (verbatim from manuscript Table `tab:decision`)

| Task family | Substrate | Navigation | Workflow | Memory | Cost profile |
|---|---|---|---|---|---|
| Generation-centric (n=53) | Hybrid, 30/53 | Feedback or structured, 39/53 | Stateless linear, 36/53 | Semantic, 42/53, mostly static | Low; index once, query at rest |
| Issue resolution, repair, localization, revision (n=37) | Hybrid, 32/37 | Agentic, 22/37 | Agentic feedback loop, 23/37 | Hybrid episodic–semantic, 20/37 | High; exploration, validation, long trajectories |
| Comprehension, search, traceability, review, impact analysis (n=16) | Mixed, 8/16 | Single-pass, 13/16 | Stateless linear, 15/16 | Semantic, 14/16, mostly static | Low; one-shot retrieval |
| Transformation, refactoring, synchronization, unified (n=15) | Hybrid, 14/15 | Feedback or agentic, 12/15 | Agentic or reactive, 11/15 | Semantic with triggered update, 8/15 | Moderate; repeated re-analysis |
| Testing and test-maintenance (n=9) | Hybrid, 9/9 | Agentic or feedback, 9/9 | Reactive loop, 5/9 | Hybrid episodic–semantic, 6/9 | Moderate; execution and validation |

---

## 2. How to reconstruct a count

Task-family membership (from Section 4 / `06_PUBLISHED_TABLES.md`):

- **Generation-centric**: T1, T3, T12, T17, T21 → 53
- **Issue resolution, repair, localization, revision**: T2, T8, T13, T14, T20, T26, T27 → 37
- **Comprehension, search, traceability, review, impact analysis**: T4, T7, T9, T11, T15 → 16
- **Transformation, refactoring, synchronization, unified**: T5, T10, T16, T19, T22, T23, T25 → 15
- **Testing and test-maintenance**: T6, T18, T24 → 9

Example: within the generation-centric family (n=53), the substrate is *pure*
for L1–L4 (23 studies) and *hybrid* for L5–L14 (30 studies), recovering the
"Hybrid, 30/53" cell. Navigation "feedback or structured (39/53)" is the sum of
the feedback/query-enhancement/fusion/refinement/adaptive family and the
structured/staged/dependency-aware family within the task family. Workflow
"stateless linear (36/53)" is the P1 count in the family. Memory "semantic
(42/53)" is the M2 count. The remaining families follow identically from the CSV.

---

## 3. Use

The table is intended as a starting design guide: it summarises, for each task
family, the configuration most frequently observed in the corpus, not a
prescriptive optimum. Because it reports observational co-occurrence, a cell
states what the field predominantly does for that family, not what is causally
best. See Section 8.4 (Threats to Validity) of the manuscript for the
interpretation limits that attach to descriptive co-occurrence evidence.
