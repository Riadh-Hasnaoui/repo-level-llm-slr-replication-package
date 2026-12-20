# Industrial Evidence — the six primary studies with industrial deployments

This file documents the six primary studies in the corpus that report
industrial- or large-organisation-scale deployments, supporting **Sec. 8.2**
(Research Gaps) on the industrial coverage of the reviewed corpus. Each study is a corpus member with a full classification in
`01_PER_STUDY_CLASSIFICATION.csv`; the settings and scale below are transcribed
from the per-study extraction registers in `08_STUDY_EXTRACTION_REGISTERS/`.

> **Provenance.** Every value is transcribed from the corresponding study's
> extraction register. Nothing is inferred. Where a register reports a cost or
> scale figure, it is given here as reported by the primary study.

---

## The six studies

| # | Study | Citation key | Industrial setting | Scale / deployment | Classification | Register |
|---|---|---|---|---|---|---|
| 74 | RevMate | `Olewicki2026` | **Mozilla + Ubisoft** | Six-week live deployment; human-reviewer control; patch-acceptance 8.1 % (Mozilla) / 7.2 % (Ubisoft) | L7/O1/N7/I2/T11/P4/G1/TC0/M3 | Batch 8 (71–80) |
| 117 | AskGraph | `YangAskGraph2025` | **Philips Healthcare** | Codebase graph of 500 K+ nodes and 2 M+ edges; 420-question industry benchmark | L2/O3/N1/I1/T4/P1/G1/TC0/M2 | Batch 13 (111–120) |
| — | RAG vs fine-tuning | `WangRAGvsFT2025` | **Industry (large proprietary codebase)** | 120,000 files | L6/O6/N11/I6/T1/P1/G1/TC0/M2 | Batch 11 (91–100) |
| 96 | ProCC | `TanMultiRAG2025` | **Kuaishou** | Private-domain code-completion benchmark | L7/O1/N10/I1/T1/P1/G1/TC1/M2 | Batch 11 (91–100) |
| 75 | MicroLoc | `Oskooei2025` | **Microservices codebase** | DNext: 46 repositories, 1.1 M LOC | L7/O12/N15/I1/T13/P4/G2/TC2/M2 | Batch 8 (71–80) |
| 118 | WeChat RAG | `YangWeChat2025` | **WeChat (Tencent)** | 1,669 internal repositories | L1/O6/N9/I1/T1/P1/G1/TC0/M2 | Batch 13 (111–120) |

---

## Organisation domains (for clarity)

- **Mozilla** — browser / open-source foundation; **Ubisoft** — video-game studio.
- **Philips Healthcare** — healthcare technology.
- **Kuaishou** — short-video platform.
- **WeChat (Tencent)** — messaging / social super-app.
- **DNext (Oskooei2025)** — microservices codebase; **RAG vs fine-tuning (WangRAGvsFT2025)** — an unnamed large industrial codebase.

---

## Notes

- These six are the studies whose extraction records a named industrial or
  large-organisation deployment; they are reported in **Sec. 8.2** as the
  industrial-scale evidence that the peer-reviewed corpus does contain.
- Commercial end-user products such as Copilot, Cursor, Claude Code, Aider,
  and Sourcegraph Cody are **not** in this set because they
  do not publish peer-reviewed methodological papers; this is an evidentiary
  boundary of a peer-reviewed SLR, discussed as an external-validity
  limitation in **Sec. 8.4** of the manuscript.
- The per-study classifications above are fully consistent with
  `01_PER_STUDY_CLASSIFICATION.csv` and `supplementary_classification_table_with_pubtype.csv`.
