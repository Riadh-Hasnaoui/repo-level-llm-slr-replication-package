# Category dictionary — every code used in the classification, its definition, and its frequency

This file lets a reader resolve any label in `01_COMPLETE_PER_STUDY_CLASSIFICATION.csv` to its human-readable definition and to the number of studies carrying it. Frequencies are computed from the deposited table (all sum to 130).

## D1 Information Substrate

| Code | Definition | n | % of 130 |
|---|---|---:|---:|
| L1 | Lexical & Syntactic | 30 | 23.1 |
| L2 | Structural & Semantic | 4 | 3.1 |
| L3 | Dynamic & Execution | 1 | 0.8 |
| L4 | Abstracted & Distilled | 2 | 1.5 |
| L5 | Hybrid Lexical-Structural-Diagnostic | 3 | 2.3 |
| L6 | Hybrid Lexical-Structural | 34 | 26.2 |
| L7 | Dual-View Lexical-Distilled | 9 | 6.9 |
| L8 | Hybrid Lexical-Structural-Distilled | 7 | 5.4 |
| L9 | Static-Dynamic-External Fact | 1 | 0.8 |
| L10 | Hybrid Lexical-Structural-Execution-Distilled | 19 | 14.6 |
| L11 | Hybrid Lexical-Diagnostic | 2 | 1.5 |
| L12 | Hybrid Lexical-Structural-Execution | 13 | 10.0 |
| L13 | Hybrid Lexical-Structural-Diagnostic-Distilled | 3 | 2.3 |
| L14 | Hybrid Lexical-Execution | 2 | 1.5 |

## D2 Organization & Indexing

| Code | Definition | n | % of 130 |
|---|---|---:|---:|
| O1 | Flat Vector Space | 20 | 15.4 |
| O2 | Inverted Lexical Index | 9 | 6.9 |
| O3 | Relational Code Graph | 12 | 9.2 |
| O4 | Hierarchical File System | 26 | 20.0 |
| O5 | Hybrid Structured Dependency Graph & Lexical Snippet Corpus | 18 | 13.8 |
| O6 | Hybrid Sparse & Dense Indexing | 17 | 13.1 |
| O7 | LSP-Indexed Workspace | 2 | 1.5 |
| O8 | Segmented Hash Lookup Tables | 2 | 1.5 |
| O9 | Integrated Hybrid Graph-Vector-Lexical Index | 6 | 4.6 |
| O10 | Hierarchical Dual-View Graph Substrate | 6 | 4.6 |
| O11 | Native Version Control Repository History | 5 | 3.8 |
| O12 | Hierarchical JSON Summary Store | 2 | 1.5 |
| O13 | Global Shared Message Pool | 2 | 1.5 |
| O14 | Flat Tagged Token Sequence Dataset | 1 | 0.8 |
| O15 | Hybrid Hierarchical File-Tree and Dense Vector Index | 1 | 0.8 |
| O16 | Relational Metainfo Database | 1 | 0.8 |

## D3 Context Navigation

| Code | Definition | n | % of 130 |
|---|---|---:|---:|
| N1 | Static / One-Shot Retrieval | 28 | 21.5 |
| N2 | Rule-Based Traversal | 11 | 8.5 |
| N3 | Reactive / Iterative Retrieval | 6 | 4.6 |
| N4 | Proactive Agentic Exploration | 22 | 16.9 |
| N5 | Hybrid Deterministic-Reactive Retrieval | 15 | 11.5 |
| N6 | Decomposed Plan-Based Retrieval | 3 | 2.3 |
| N7 | Two-Stage Query Enhancement Retrieval | 6 | 4.6 |
| N8 | Iterative Query Fallback Strategy | 1 | 0.8 |
| N9 | Fused Retrieval | 4 | 3.1 |
| N10 | Adaptive Retrieval Selection | 4 | 3.1 |
| N11 | Similarity and Dependency-Based Navigation | 7 | 5.4 |
| N12 | Statistical Bug-Tailored Selection | 1 | 0.8 |
| N13 | Search-Expand-Refine Navigation | 4 | 3.1 |
| N14 | MCTS-Guided Repository Exploration | 2 | 1.5 |
| N15 | Two-Phase Hierarchical Top-Down Search | 2 | 1.5 |
| N16 | Hybrid Rule-Based, Proactive, and Reactive Navigation | 11 | 8.5 |
| N17 | Sequential Two-Phase Divide-and-Conquer Navigation | 2 | 1.5 |
| N18 | Three-Step Hierarchical Top-Down Refinement | 1 | 0.8 |

## D4 Context Integration

| Code | Definition | n | % of 130 |
|---|---|---:|---:|
| I1 | In-Context Injection / Stateless | 59 | 45.4 |
| I2 | Episodic Memory / Stateful | 25 | 19.2 |
| I3 | Parametric Fine-Tuning | 5 | 3.8 |
| I4 | Joint Attention Layer Fusion | 1 | 0.8 |
| I5 | Iterative Logit Recalibration | 2 | 1.5 |
| I6 | Hybrid In-Context, Iterative, and Parametric Integration | 9 | 6.9 |
| I7 | Hybrid In-Context & Attention-Fusion Integration | 3 | 2.3 |
| I8 | Hybrid In-Context, Parametric, and Attention-Fusion Integration | 5 | 3.8 |
| I9 | Non-Parametric Graph Embedding Propagation | 1 | 0.8 |
| I10 | Persistent Graph-Based Plan State | 3 | 2.3 |
| I11 | Hybrid In-Context & Parametric Integration | 5 | 3.8 |
| I12 | Structured Working Memory | 6 | 4.6 |
| I13 | Sequential CoT-Injection & Iterative Refinement | 6 | 4.6 |

## SE Task Category

| Code | Definition | n | % of 130 |
|---|---|---:|---:|
| T1 | Context-Aware Code Completion (Micro-Generation) | 44 | 33.8 |
| T2 | End-to-End Issue Resolution (Bug Fixing) | 21 | 16.2 |
| T3 | Feature Engineering & Repository Evolution (Macro-Generation) | 2 | 1.5 |
| T4 | Repository-Level Question Answering / Codebase Chat | 4 | 3.1 |
| T5 | Holistic Code Migration & Refactoring (Translation) | 5 | 3.8 |
| T6 | Dependency-Aware Test Generation | 7 | 5.4 |
| T7 | NL-PL Code Search and Summarization | 8 | 6.2 |
| T8 | Static Analysis-Driven Automated Code Repair | 1 | 0.8 |
| T9 | Issue-Commit Linking / Software Traceability Recovery | 2 | 1.5 |
| T10 | Unified Retrieval-Augmented Multi-Task Coding Assistance | 4 | 3.1 |
| T11 | Automated Code Review / Review Comment Generation | 1 | 0.8 |
| T12 | Retrieval-Augmented Code Generation | 2 | 1.5 |
| T13 | Multi-Scenario Repository-Level Code Localization | 5 | 3.8 |
| T14 | Automated Program Repair | 6 | 4.6 |
| T15 | Repository-Level Impact Analysis | 1 | 0.8 |
| T16 | Unified Repository Comprehension and Reconstruction | 1 | 0.8 |
| T17 | Autonomous Repository Generation from Scratch | 3 | 2.3 |
| T18 | Automated Test Repair | 1 | 0.8 |
| T19 | Automated Merge Conflict Resolution | 1 | 0.8 |
| T20 | General-Purpose Agentic Issue Resolution | 2 | 1.5 |
| T21 | Repository-Level Iterative Code Generation | 2 | 1.5 |
| T22 | Automated Cross-Artifact Repository Synchronization | 1 | 0.8 |
| T23 | Unified Repository-Level Software Engineering | 2 | 1.5 |
| T24 | Automated Issue-Reproducing Test Case Generation | 1 | 0.8 |
| T25 | Autonomous Repository-Level Software Refactoring | 1 | 0.8 |
| T26 | Project-Level Fault Localization | 1 | 0.8 |
| T27 | Automated Code Revision | 1 | 0.8 |

## Functional Pipeline

| Code | Definition | n | % of 130 |
|---|---|---:|---:|
| P1 | Stateless Linear Pipeline | 58 | 44.6 |
| P2 | Reactive Loop Pipeline | 22 | 16.9 |
| P3 | Agentic Feedback Loop | 35 | 26.9 |
| P4 | Multi-Stage Sequential Pipeline | 14 | 10.8 |
| P5 | Dual-Mode Plug-in Pipeline | 1 | 0.8 |

## Memory Granularity

| Code | Definition | n | % of 130 |
|---|---|---:|---:|
| G1 | Granular memory preserving concrete repository artifacts. | 81 | 62.3 |
| G2 | Abstract memory using summaries, sketches, signatures, or distilled representations | 13 | 10.0 |
| G3 | Multi-granular memory combining multiple levels of detail | 36 | 27.7 |

## Temporal Consistency

| Code | Definition | n | % of 130 |
|---|---|---:|---:|
| TC0 | Temporal consistency not addressed. | 47 | 36.2 |
| TC1 | Static memory built or indexed once and queried at rest | 48 | 36.9 |
| TC2 | Triggered update from commits, diffs, diagnostics, tests, tools, or validation | 28 | 21.5 |
| TC3 | Continuous consistency during an active workflow | 7 | 5.4 |

## Memory Type

| Code | Definition | n | % of 130 |
|---|---|---:|---:|
| M0 | No explicit semantic or episodic memory architecture reported. | 2 | 1.5 |
| M1 | Episodic-only memory based on task-specific history | 9 | 6.9 |
| M2 | Semantic-only memory storing durable repository knowledge | 75 | 57.7 |
| M3 | Hybrid episodic--semantic memory | 44 | 33.8 |
