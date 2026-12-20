# Search Execution Record

This record documents the search strategies executed for the systematic literature review, with the verbatim query strings, field scope, filters, execution dates, and record counts for every source. It is the machine-readable companion to Appendix A of the article and to the PRISMA flow.

## 1. Indexed databases (Route A — 1,712 records before deduplication)

### 1.1 The four-concept query string (identical in all three indexed sources)

Four concept groups joined by `AND`; within each group, terms joined by `OR`.

```
("code repository" OR "repository-level" OR "codebase" OR "cross-file" OR "multi-file" OR "monorepo")
AND
("code representation" OR "context construction" OR "retrieval-augmented" OR "RAG" OR "dense retrieval" OR "code graph" OR "knowledge graph" OR "call graph" OR "dependency graph" OR "control flow graph" OR "abstract syntax tree" OR "AST" OR "program slice" OR "hierarchical summarization" OR "code embedding" OR "code context graph" OR "hybrid retrieval" OR "graph RAG" OR "reinforcement learning context" OR "incremental context" OR "multimodal code")
AND
("large language model" OR "LLM" OR "pre-trained model" OR "language model" OR "transformer" OR "foundation model")
AND
("code completion" OR "code generation" OR "bug fixing" OR "fault localization" OR "issue resolution" OR "program repair" OR "code search" OR "code retrieval" OR "refactoring" OR "test generation" OR "unit test" OR "code review" OR "code summarization" OR "documentation generation")
```

### 1.2 IEEE Xplore — 40 records

- **Interface:** Advanced Search → Command Search (indexed metadata fields: title, abstract, author, keyword, index terms).
- **Query:** the four-concept string above.
- **Filters:** publication year 2023–2026 (applied automatically by the interface); content type journals and conference publications; sorted by newest.
- **Executed:** 21 March 2026, 08:20:45 (local wall clock).
- **Records:** 40.

### 1.3 ACM Digital Library — 962 records

- **Interface:** Advanced Search, ACM Full-Text Collection, `Anywhere` field.
- **Query:** the four-concept string above.
- **Filter:** publication date January 2020 – April 2026.
- **Executed:** 10 April 2026, 06:00:10.
- **Records:** 962.

### 1.4 Scopus — 710 records

- **Interface:** Document Search (document-level scope over title, abstract, keywords, and cited references).
- **Query:** the four-concept string above plus `AND PUBYEAR > 2019 AND LANGUAGE(english)`.
- **Filters:** `PUBYEAR > 2019`; `LANGUAGE(english)`.
- **Executed:** 26 March 2026, 09:05:30.
- **Records:** 710.

> **On the yield asymmetry (40 vs 962 vs 710).** The asymmetry is a consequence of three documented, source-specific differences. (i) IEEE Command Search indexes metadata fields only, whereas the ACM `Anywhere` field and the Scopus document scope index broader record content (abstracts, author keywords; for Scopus also cited references). (ii) The IEEE interface applies a 2023–2026 year filter automatically, whereas the ACM and Scopus filters retain records from 2020 onward. (iii) The four-concept `AND` structure requires all four concept groups to co-occur in the same metadata record, a deliberately high-precision construction. The low absolute yield of the IEEE route is consistent with that design.

## 2. Complementary sources (Route B — 32,073 raw records; 190 reports sought for retrieval)

### 2.1 Semantic Scholar (7 queries; 28,115 results)

Fields of study: Computer Science, Engineering. Date range 2020–2026; sort by citation count.

| # | Query | Executed | Results |
|---|---|---|---:|
| 1 | repository-level code representation LLM | 13 Apr 2026, 05:17:43 | 1,190 |
| 2 | code context construction large language model software engineering | 14 Apr 2026, 08:00:20 | 3,180 |
| 3 | retrieval-augmented code generation repository | 15 Apr 2026, 07:10:38 | 2,680 |
| 4 | code graph repository LLM bug fixing completion | 16 Apr 2026, 06:00:35 | 99 |
| 5 | knowledge graph code repository language model | 17 Apr 2026, 10:08:15 | 20,400 |
| 6 | hybrid RAG graph code repository representation | 18 Apr 2026, 07:16:04 | 300 |
| 7 | code review LLM repository pull request automated | 18 Apr 2026, 08:17:42 | 266 |
| | **Total** | | **28,115** |

### 2.2 arXiv (3 queries; 306 results)

Subject: `cs`. Date range 2024-02-01 to 2026-04-12.

| # | Query | Executed | Results |
|---|---|---|---:|
| 1 | "repository-level" code LLM | 12 Apr 2026, 03:11:06 | 145 |
| 2 | "code repository" representation "large language model" | 12 Apr 2026, 07:24:36 | 2 |
| 3 | "code graph" OR "graph RAG" repository completion generation | 12 Apr 2026, 10:03:09 | 159 |
| | **Total** | | **306** |

### 2.3 ACL Anthology (14 queries; 1,482 records)

Interface: `aclanthology.org` article search and volume consultation over ACL, EMNLP, NAACL, Findings tracks, and LREC-COLING, 2020–2026, sorted by relevance.

| # | Query |
|---|---|
| 1 | repository-level code generation |
| 2 | repo-level code generation |
| 3 | project-level code generation |
| 4 | repository-level code completion |
| 5 | cross-file code completion |
| 6 | repository retrieval-augmented code |
| 7 | repository code graph |
| 8 | code localization repository |
| 9 | repository-level agent code |
| 10 | repository context code LLM |
| 11 | repository-level issue resolution LLM |
| 12 | repository code question answering |
| 13 | repository-level code translation migration |
| 14 | repository-level software maintenance LLM |

- **Executed:** 24 April 2026, 08:00:47.
- **Records (raw):** 1,482 → **32** full-text candidates → **13** included studies.

### 2.4 OpenReview (15 queries; 614 records)

Interface: `openreview.net` search over ICLR, ICML, and NeurIPS submissions and accepted papers, 2020–2026.

| # | Query |
|---|---|
| 1 | repository-level code generation |
| 2 | repository-level code completion |
| 3 | repository-level software engineering LLM |
| 4 | repository code graph |
| 5 | repository retrieval code completion |
| 6 | repository-level prompt context code |
| 7 | codebase generation repository |
| 8 | repository representation LLM |
| 9 | software engineering agent |
| 10 | software engineering agent issue resolution |
| 11 | issue localization LLM agent |
| 12 | training software engineering agents |
| 13 | coding agent generalization |
| 14 | software engineering agent search |
| 15 | multi-agent software development |

- **Executed:** 30 April 2026, 08:00:47.
- **Records (raw):** 614 → **30** full-text candidates → **17** included studies (ICLR 6 + ICML 8 + NeurIPS 3). Included ICLR/ICML/NeurIPS studies are counted under the OpenReview channel of record.

### 2.5 Manual venue inspection (1,556 papers)

| Venue | Executed | Papers |
|---|---|---:|
| ICSE 2025 research track | 19 Apr 2026, 08:00:17 | 427 |
| ICSE 2026 research track | 20 Apr 2026, 07:01:19 | 426 |
| FSE 2025 | 21 Apr 2026, 04:14:27 | 309 |
| IEEE TSE January–March 2026 | 21 Apr 2026, 11:07:03 | 65 |
| ACM TOSEM 2025 | 22 Apr 2026, 03:00:47 | 242 |
| ACM TOSEM 2026 | 22 Apr 2026, 09:25:07 | 87 |
| **Total** | | **1,556** |

### 2.6 Backward and forward snowballing

Two iterations of Wohlin (2014)'s backward (reference-list) and forward (citing-article) citation searching were run, each repeated until an iteration added no new eligible study:

| Iteration | Direction | Seed | Executed (wall clock) | Unique candidates after deduplication |
|---|---|---|---|---:|
| 1 (14a) | backward + forward | preliminary included corpus | May 27, 2026, 07:01:24 | 27 (of which 8 included) |
| 2 (14b) | backward + forward | the 8 studies included in iteration 1 | May 28, 2026, 08:15:40 | 0 (convergence reached) |

Iteration 1 identified 27 unique candidate reports, of which 8 satisfied all eligibility criteria and were included. Iteration 2, seeded from those 8 newly included studies, identified no new candidate reports after deduplication against already-screened records, reaching convergence. In total, 27 unique candidate reports were assessed at full text and 8 were included in the final corpus.

## 3. Pre-selection accounting (complementary routes)

| Step | Computation | Count |
|---|---|---:|
| Raw hits (S2 + arXiv + ACL + OpenReview + venues) | 28,115 + 306 + 1,482 + 614 + 1,556 | 32,073 |
| Duplicates removed before selection | — | 18,973 |
| Not inspected (beyond S2 citation-rank triage cutoff) | — | 8,000 |
| Actually inspected at title/abstract | 18,973 + 8,000 + 5,100 = 32,073 | 5,100 |
| Excluded at title/abstract (topical) | — | 4,937 |
| Full-text candidates (websites + venues) | 5,100 − 4,937 | 163 |
| + Snowballing (Wohlin 2014, iterated to convergence; unique) | — | 27 |
| **Reports sought for retrieval** | 163 + 27 | **190** |
| Reports not retrieved | — | 0 |
| Reports assessed for eligibility | — | 190 |
| Excluded at full text | — | 138 |
| **Included from other methods** | 190 − 138 | **52** (44 + 8 snowballing) |

## 4. PRISMA reconciliation (all counts reconcile with the article)

| Step | Computation | Count |
|---|---|---:|
| Indexed databases, before deduplication | 40 + 962 + 710 | 1,712 |
| Duplicates removed | — | 620 |
| Indexed records screened (title/abstract) | 1,712 − 620 | 1,092 |
| Excluded at title/abstract | — | 877 |
| Reports sought for retrieval | 1,092 − 877 | 215 |
| Reports not retrieved | — | 7 |
| Full-text eligibility assessed (indexed route) | 215 − 7 | 208 |
| Excluded at full text (indexed route) | — | 130 |
| Added by indexed route | 208 − 130 | 78 |
| Included from complementary routes | ACL 13 + OpenReview 17 + S2 6 + arXiv 6 + manual 2 | 44 |
| Included from snowballing | — | 8 |
| **Final corpus** | 78 + 44 + 8 | **130** |
