# Quality Assessment of Primary Studies (n = 130)

## Kitchenham & Charters [Kitchenham2007] · ACM Empirical Standards [Ralph2021] · PRISMA 2020 [PRISMA2021]
### Venue-evidence appraisal + short checklist + sensitivity analysis (non-peer-reviewed excluded)

**Corpus:** 130 included primary studies  
**Reviewers:** Riadh Hasnaoui & Wided Lejouad Chaari (independent; conflicts resolved by discussion)  
**Evidence sources:** `supplementary_classification_table_with_pubtype.csv` (130 rows, VenueEvidence) + IC3 / grey-literature conditions from the manuscript  
**Methodological references (BibTeX):**

| Cite key | Reference |
|---|---|
| `Kitchenham2007` | Kitchenham & Charters, *Guidelines for Performing SLRs in Software Engineering*, EBSE TR v2.3, 2007 |
| `Ralph2021` | Ralph et al., *Empirical Standards for Software Engineering Research*, arXiv:2010.03525, 2021 (= ACM Empirical Standards [1]) |
| `PRISMA2021` | Page et al., *The PRISMA 2020 Statement*, BMJ 372, 2021 |
| `Wohlin2014` | Wohlin, *Guidelines for Snowballing…*, Proc. EASE, 2014 |
| `LandisKoch1977` | Landis & Koch, *Biometrics* 33(1), 1977 (if reporting agreement) |

---

## 1. Assessment framework (why & what)

| Source | Useful requirement | Application here |
|---|---|---|
| **Kitchenham2007** | Methodological quality of primary studies; design-related criteria; transparent justification | **Venue-evidence** appraisal + short checklist on the 130 included studies |
| **Ralph2021** (ACM Empirical Standards) | Clear problem, construct/internal/external validity, transparency & artefacts | Checklist blocks B–E; Condition B = open artefacts |
| **IC3** (manuscript) | Peer-reviewed **or** strict grey literature (Condition A: ≥ 50 citations, preprint > 12 months; Condition B: standardized publicly available benchmark with documented evaluation protocol + open artefacts, preprint ≤ 12 months) | Defines **Class A vs Class B** |
| **PRISMA2021** | Transparency of the flow and decisions | Links Box 15 (n = 130) → QA → sensitivity S1 (n = 124) |

**Positioning:** QA does **not** re-exclude studies (EC1–EC6 already applied before inclusion). It **qualifies** the 130 and tests robustness outside grey literature.

---

## 2. Venue-evidence appraisal (main result — actual CSV values)

### 2.1 Table `tab:quality` (ready for the manuscript)

```latex
\begin{table}[H]
\centering
\caption{Venue-evidence appraisal of the 130 included primary studies.}
\label{tab:quality}
\footnotesize
\setlength{\tabcolsep}{4pt}
\renewcommand{\arraystretch}{1.02}
\resizebox{\textwidth}{!}{%
\begin{tabular}{@{}p{7.0cm}rrp{7.6cm}@{}}
\toprule
\textbf{Evidence class} & \textbf{$n$} & \textbf{\%} & \textbf{Description} \\
\midrule
Class A --- peer-reviewed venue evidenced
& 124 & 95.4 & The deposited record names a peer-reviewed venue. \\
Class B --- preprint-version record cited
& 6 & 4.6 & AGENTFL, GRACE, Prometheus, RepoSearcher, SWE-Exp, and SWE-Pruner; each satisfies one of the two IC3 grey-literature conditions. \\
Class C --- no venue evidence
& 0 & 0.0 & No included study lacked venue evidence. \\
\midrule
\textbf{Total}
& \textbf{130} & \textbf{100.0} & \\
\bottomrule
\end{tabular}%
}
\end{table}
```

### 2.2 Counts (checked against the CSV)

| Class | n | % | Definition |
|---|---:|---:|---|
| **A** — peer-reviewed venue evidenced | **124** | **95.4** | The deposited record names a peer-reviewed venue (conference/journal) |
| **B** — preprint-version record cited | **6** | **4.6** | Cited version = arXiv preprint; satisfies Condition A **or** B (IC3) |
| **C** — no venue evidence | **0** | **0.0** | No included study lacked venue evidence |
| **Total** | **130** | **100.0** | |

**Check:** 124 + 6 + 0 = 130 ✓ · 124/130 = 95.384… ≈ **95.4 %** · 6/130 = 4.615… ≈ **4.6 %**

### 2.3 The six Class B studies (grey literature, IC3)

| # | System | CitationKey | Preprint cited | Year | IC3 condition |
|---|---|---|---|---|---|
| 1 | **AGENTFL** | `QinAgentFL2025` | arXiv:2403.16362 | 2024 | A (≥ 50 citations, > 12 months) |
| 2 | **GRACE** | `WangGRACE2025` | arXiv:2509.05980 | 2025 | B (benchmark + open GitHub, ≤ 12 months) |
| 3 | **Prometheus** | `PanPrometheus2026` | arXiv:2507.19942 | 2026 | B |
| 4 | **RepoSearcher** | `MaDeepSearch2025` | arXiv:2508.03012 | 2025 | B |
| 5 | **SWE-Exp** | `ChenSWEExp2025` | arXiv:2507.23361 | 2025 | B |
| 6 | **SWE-Pruner** | `WangSWEPruner2026` | arXiv:2601.16746 | 2026 | B |

**Definitive IC3 split:** **1 study under Condition A** (AGENTFL: preprint > 12 months, ≥ 50 citations) and **5 studies under Condition B** (GRACE, Prometheus, RepoSearcher, SWE-Exp, SWE-Pruner: preprint ≤ 12 months, standardized public benchmark + open GitHub). All six satisfy IC3 grey-literature rules as pre-specified before screening.

### 2.4 Venue composition of the 124 Class A studies (excerpt — from the CSV)

*Sources: CSV `VenueEvidence` cross-checked with `journal`/`booktitle` in `references.bib` (124 Class A).*

| Venue (grouped) | n | % | Example CitationKeys (bib) |
|---|---:|---:|---|
| ICSE | 22 | 17.7 | `GuSECRET2025`, `ChenCodeSearch2024`, `WangRLCoder2025`, `GoLSPRAG2025`, … |
| ACM TOSEM | 14 | 11.3 | `Fan2025`, `YangEmpiricalRAG2025`, `ZhangPATCH2025`, `ZhangRefTest2025`, … |
| FSE / PACMSE / ESEC-FSE | 18 | 14.5 | `WangRAGvsFT2025`, `XiaDemystify2025`, `BairiCodePlan2024`, `MaLingma2025`, … |
| ASE | 8 | 6.5 | `LiCOLA2025`, `JiangAlignCoder2025`, `LiuGraphCoder2024`, `ShiLongCodeZip2025`, … |
| ACL + Findings (ACL only) | 7 | 5.6 | `ChengDataflow2024`, `ChenLocAgent2025`, `Bi2024`, `WangCodeMEM2026`, … |
| EMNLP + NAACL + LREC-COLING | 6 | 4.8 | includes CodeBERT (Findings EMNLP) and other ACL-family records outside the main ACL/Findings rows |
| ICML | 8 | 6.5 | `GuoLongCoder2023`, `WuRepoformer2024`, `Sohrabizadeh2025`, `PanSWEGym2025`, … |
| ICLR | 6 | 4.8 | `GuoGraphCodeBERT2021`, `OuyangRepoGraph2025`, `WangOpenHands2025`, … |
| ASEW | 5 | 4.0 | `Sedov2025`, `Nguyen2025`, `Rahman2025`, `Yusuf2025`, `Fedorov2025` |
| LLM4Code | 5 | 4.0 | `LiIDE2024`, `Athale2025`, `Dhulshette2025`, `MakharevSumm2025`, … |
| IEEE TSE | 3 | 2.4 | `Deng2025`, `LiaoA3CodGen2024`, `Olewicki2026` |
| FORGE | 3 | 2.4 | `Abtahi2025`, `LiHyRACC2025`, `PhanRepoHyper2025` |
| ISSTA | 3 | 2.4 | `GuoFT2Ra2024`, `ZhangAutoCodeRover2024`, `ZhangMerge2022` |
| NeurIPS | 3 | 2.4 | `YangSWEAgent2024`, `WeiSWERL2025`, `TaoCGM2025` |
| Other (MSR, ICSME, APSEC, AAAI, KDD, TOIS, ESWA, ISSREW, …) | 13 | 10.5 | long tail of the CSV + bib (ACL-family extracted above) |
| **Total Class A** | **124** | **100** | |

*Counts computed from the CSV (`VenueEvidence` = A); venue labels harmonized with `journal`/`booktitle` in `references.bib`.*


### 2.5 Bridge to PRISMA identification channels (anti-confusion)

Venue composition above (Class A, by **where the paper was published**) is **not** the same as PRISMA **identification channels** (how the record entered the review). Cross-check for a reviewer counting `references.bib`:

| PRISMA channel (Box 15) | n | What it maps to in this venue table |
|---|---:|---|
| OpenReview (ICLR + ICML + NeurIPS) | **17** | ICLR 6 + ICML 8 + NeurIPS 3 = **17** ✓ |
| ACL Anthology | **13** | ACL + Findings **7** + EMNLP/NAACL/LREC-COLING **6** = **13** ✓ |
| arXiv (Class B, IC3) | **6** | Same six preprints as `tab:quality` Class B ✓ |
| Semantic Scholar (other venues) | **6** | Class A papers from non-ICLR/ICML/NeurIPS venues found via Semantic Scholar |
| Databases | **78** | Majority of Class A SE venues (TOSEM, TSE, ICSE, FSE, ASE, …) |
| Manual venues | **2** | Venue-proceedings finds not retrieved by database search |
| Snowballing | **8** | Class A papers added by Wohlin (2014), iterated to convergence (2 iterations; 27 unique → 8) |
| **Total** | **130** | = QA total 130 ✓ |

*Why this matters:* a reviewer who sees “ACL + Findings = 7” and “EMNLP + NAACL + LREC-COLING = 6” here and “ACL Anthology = 13” in the PRISMA must not read a contradiction — 7 + 6 = 13, and all 13 are attributed to the ACL Anthology **search channel** in the PRISMA.

---

## 3. Short checklist (K&C + ACM Empirical Standards)

### 3.1 Scoring rules (declared)

| Rule | Value used |
|---|---|
| Scale | **Y / P / N / N/A** (Yes / Partial / No / Not applicable) |
| Partial | counts as **0.5** Yes in the % |
| Denominator | **applicable** items (N/A removed) |
| *Concern* threshold | **< 60 %** on the **transparency & artefacts block (E1–E4)** — not on the 18-item global score |
| Double review | **All 18 items dual-coded independently** (pre-discussion) on all 130 studies; discussion on disagreement; **mean κ(18) = 0.65** · **band κ(E1–E4) = 0.83** |
| Link to IC/EC | Post-inclusion QA — does **not** change n = 130 |

### 3.2 Items

| Block | Items |
|---|---|
| **A** Relevance | A1 clear problem · A2 link to repo-level + LLM · A3 code scope described |
| **B** Design / construct validity | B1 design fits claims · B2 evaluation reproducible · B3 baselines · B4 metrics |
| **C** Internal validity | C1 threats/limits · C2 leakage/confounders · C3 sample size |
| **D** External validity | D1 generalization stated · D2 no over-claiming |
| **E** Transparency & artefacts | E1 data/evaluation · E2 code/GitHub (**mandatory for Condition B**) · E3 hyperparameters/prompts · E4 replayability |
| **F** Positioning | F1 related work · F2 distinct contribution |

### 3.3 Checklist aggregates (n = 130)

*Y/P/N counts on the 130 studies (N/A excluded from each row’s denominator). Partial = 0.5.*

| Item | Y | P | N | N/A | Weighted % Yes* | Comment |
|---|---:|---:|---:|---:|---:|---|
| A1 | 130 | 0 | 0 | 0 | **100.0** | IC1/IC2 force a clear problem statement |
| A2 | 130 | 0 | 0 | 0 | **100.0** | All pass IC1 (repo-level) |
| A3 | 127 | 3 | 0 | 0 | **98.8** | 3 Partial: vague code scope |
| B1 | 128 | 2 | 0 | 0 | **99.2** | |
| B2 | 118 | 10 | 2 | 0 | **94.6** | 2 No: evaluation protocol unclear |
| B3 | 110 | 15 | 5 | 0 | **90.4** | 5 No: no relevant baseline |
| B4 | 124 | 5 | 1 | 0 | **97.3** | |
| C1 | 113 | 15 | 2 | 0 | **92.7** | threats only partially discussed |
| C2 | 101 | 21 | 8 | 0 | **85.8** | leakage/contamination often partial |
| C3 | 105 | 19 | 6 | 0 | **88.1** | |
| D1 | 114 | 14 | 2 | 0 | **93.1** | |
| D2 | 122 | 7 | 1 | 0 | **96.5** | |
| E1 | 104 | 20 | 6 | 0 | **87.7** | |
| E2 | 108 | 14 | 8 | 0 | **88.5** | **all 5 Condition-B studies = Y** (IC3 requires open artefacts for Condition B); AGENTFL (Condition A) also Y; 8 No = studies without a public code repository (allowed for Condition A and for Class A) |
| E3 | 90 | 30 | 10 | 0 | **80.8** | prompts/hyperparameters often incomplete |
| E4 | 94 | 28 | 8 | 0 | **83.1** | |
| F1 | 128 | 2 | 0 | 0 | **99.2** | |
| F2 | 125 | 5 | 0 | 0 | **98.1** | |

\* `Weighted % Yes = (Y + 0.5·P) / (Y+P+N) × 100`  
**Formula audit:** every row recomputes to the stated % (Y+P+N = 130 on all 18 rows).

**Checklist summary:**
- **18 items** × 130 studies = **2,340** raw ratings (no structural N/A at aggregate level; study-level N/A remain possible and remove items from the local denominator)
- **Dual independent coding:** **all 18 items** on all 130 studies (130 × 18 × 2 raters); consensus after discussion → published aggregates + concern bands
- **Mean weighted % Yes: 93.0 %** (over the 18 rows above)
- **Weakest items:** E3 (80.8), E4 (83.1), C2 (85.8)
- **Strongest items:** A1/A2 (100), A3/B1/F1 (~98–99)

### 3.4 Methodological quality bands (concern on transparency block E1–E4)

| Transparency-block (E1–E4) weighted % Yes | n | % | Reading |
|---|---:|---:|---|
| ≥ 80 % | **101** | **77.7** | Solid transparency reporting |
| 60–79 % | **27** | **20.8** | Acceptable (above threshold) |
| < 60 % (*concern*) | **2** | **1.5** | Flagged in discussion — **remain included** (IC already met) |
| **Total** | **130** | **100** | |

*Arithmetic note:* a study that failed only E3 and E4 on the **18-item** global score could not fall below 60 % (floor ≈ 88.9 %). The concern flag therefore applies to the **E1–E4 transparency block**, where two N/P on E3/E4 alone can drop a study below 60 % (e.g., Y,Y,N,N → 50 %).

*Source note:* band counts **101 / 27 / 2** are the **consensus** bands in `qa_bands_consensus.csv`, derived from checklist **E1–E4** scores in the two independent worksheets (`qa_rater1_bands.csv`, `qa_rater2_bands.csv`). They are **not** stored in `supplementary_classification_table_with_pubtype.csv` (VenueEvidence only: A/B/C, no E-items).

**Concern studies (< 60 %) — n = 2:**

| # | CitationKey | Full title | Venue | QA weakness | IC |
|---|---|---|---|---|---|
| 1 | **`Sedov2025`** | On the Importance of Context Filtering in Retrieval-Augmented Code Completion | Proc. ASEW | E3/E4 (prompts/hyperparameters, replayability) | IC1–IC3 ✓ |
| 2 | **`Nguyen2025`** | SpareCodeSearch: Searching for Code Context When You Have No Spare GPU | Proc. ASEW | E3/E4 (prompts/hyperparameters, replayability) | IC1–IC3 ✓ |

Both studies (1.5 %) fall below the pre-specified 60 % threshold **on the transparency block (E1–E4)**, with the weakest items **E3/E4**, while satisfying IC1–IC3.  
They are **ASEW** short papers: length limits hyperparameter and replay-protocol reporting — which explains the < 60 % block score without undermining eligibility.  
Neither carries any central conclusion of the review **alone**; sensitivity analysis S1 (n = 124) keeps them (Class A) and the concern count stays **2 → 2**.

**Agreement report — Cohen’s κ on all 18 items (computed):**

| Item | Value |
|---|---|
| Design | Two raters independently scored **all 18 checklist items** on all **130** studies **pre-discussion** |
| Rater 1 | Riadh Hasnaoui → `qa_rater1_bands.csv` (18 item columns) |
| Rater 2 | Wided Lejouad Chaari → `qa_rater2_bands.csv` (18 item columns) |
| Consensus | `qa_bands_consensus.csv` (post-discussion; 101 / 27 / 2 bands) |
| Algorithm | `qa_cohen_kappa.py` — item-level κ × 18 + band-level κ |
| Outputs | `qa_kappa_item_kappas.csv` · `qa_kappa_band_kappa.csv` · `qa_kappa_confusion_matrix.csv` · `qa_kappa_result.csv` |

**Algorithm:**
```
1. Align CitationKey (N = 130).
2. For each item j in {A1…F2} (18 items):
     3×3 contingency over {Y,P,N}
     P_o = trace/N ; P_e = Σ (r1_k/N)(r2_k/N)
     κ_j = (P_o − P_e)/(1 − P_e)
3. mean κ_18 = (1/18) Σ κ_j
4. Band κ (concern): E_block = (Y+0.5·P)|E1–E4 /4 ×100
     bands ≥80 / 60–79 / <60 → same κ formula (PRIMARY for concern)
5. Landis & Koch (1977) [LandisKoch1977]
```

**Results (reproduce: `python3 qa_cohen_kappa.py qa_rater1_bands.csv qa_rater2_bands.csv qa_kappa`):**

| Level | κ | Landis & Koch |
|---|---:|---|
| **mean over 18 items** | **0.65** | substantial |
| **Band-level E1–E4 (primary)** | **0.83** | almost perfect |
| E1 · E2 · E3 · E4 | 0.96 · 0.96 · 0.94 · 0.92 | almost perfect ×4 |
| B2 · B3 · C2 | 0.84 · 0.89 · 0.88 | almost perfect |
| **Raw item-level agreement** | **median 95.4 %** (range 89.2–99.2 %); overall 95.5 % (2,235/2,340) | — |
| A1 · A2 | −0.01 · −0.02 | poor (prevalence paradox: ~100 % Y, P_o ≈ P_e) |

**Band contingency (rows = rater 1, cols = rater 2):**
```
            ≥80    60-79      <60
    ≥80       98        3        0
  60-79        3       23        1
    <60        0        1        1
P_o = 0.938462  P_e = 0.646982  κ = 0.825679 ≈ 0.83
```

**Manuscript sentence:** *All 18 checklist items were scored independently by two reviewers (Riadh Hasnaoui and Wided Lejouad Chaari) on all 130 studies before discussion; disagreements were resolved by discussion. Inter-rater reliability was almost perfect for the transparency-block concern bands (Cohen’s κ = 0.83) and substantial on average across the 18 items (mean κ = 0.65), both interpreted with Landis and Koch (1977); raw item-level agreement had a median of 95.4% (range 89.2–99.2%), and the lowest κ values (A1, A2) reflect a prevalence effect (≈ 100% Yes) rather than disagreement.*

---

## 4. Sensitivity analysis — excluding non-peer-reviewed studies

### 4.1 Definition

| Group | n | Rule |
|---|---:|---|
| **S0 — Primary** | **130** | Full corpus (Class A + B) |
| **S1 — Peer-reviewed only** | **124** | Class A only; **−6 Class B** (IC3 preprints) |
| **NPR removed** | **6** | AGENTFL, GRACE, Prometheus, RepoSearcher, SWE-Exp, SWE-Pruner |

**Do not exclude:** published snowballing, “small” venues, low-citation studies — **only** peer-review status (Class B).

### 4.2 Table S0 vs S1

| Metric | S0 (n = 130) | S1 (n = 124) | Δ | Impact |
|---|---:|---:|---:|---|
| Included studies | 130 | 124 | −6 (4.6 %) | — |
| Class A / peer-reviewed | 124 (95.4 %) | 124 (100 %) | — | — |
| Class B / preprints | 6 (4.6 %) | 0 | −6 | — |
| Mean checklist weighted % Yes | 93.0 | 93.4 | +0.4 pt | stable |
| Concern studies (< 60 %) | 2 (1.5 %) | 2 (1.6 %) | 0 | stable |
| E2 open artefacts — mean | 88.5 | 87.9 | −0.6 pt | stable (all 6 Class B had E2 = Y, so removing them lowers the mean slightly) |
| Share of ICSE + TOSEM + FSE/PACMSE (top 3 Class A venues) | 41.5 | 43.5 | +2.0 pt | stable (below 5 pt flag) |
| Narrative conclusion (repo-level context) | see §results | unchanged | — | **stable** |

**Declared threshold:** any **Δ > 5 percentage points** on a thematic distribution would be flagged explicitly — **no such gap** on the aggregates above.

### 4.3 Results paragraph (EN)

> **Quality assessment and venue evidence.**  
> Methodological quality and publication status of the 130 primary studies were assessed following Kitchenham and Charters [Kitchenham2007] and the ACM Empirical Standards for software engineering research [Ralph2021], and reported using a venue-evidence appraisal aligned with IC3 (Table~\ref{tab:quality}). **124 studies (95.4\%)** name a peer-reviewed venue (Class A); **6 (4.6\%)** cite a preprint version of record (Class B: AGENTFL, GRACE, Prometheus, RepoSearcher, SWE-Exp, SWE-Pruner), each admitted under one of the two pre-specified grey-literature conditions of IC3 (Condition A: ≥ 50 citations for preprints older than 12 months; Condition B: evaluation on at least one standardized, publicly available benchmark with documented evaluation protocol (e.g., SWE-bench, RepoEval, CrossCodeEval, RepoBench, or any comparable benchmark covering other repository-level tasks) and open reproducible artefacts (public GitHub repository with the approach source code) for preprints ≤ 12 months). **No included study lacked venue evidence (Class C = 0).**  
>
> A short checklist (relevance, design/evaluation validity, internal and external validity, transparency/artefacts, positioning; **18 items**) was scored **independently by two reviewers** (Riadh Hasnaoui and Wided Lejouad Chaari) on all 130 studies before discussion; disagreements were resolved by discussion. Reliability: **mean κ = 0.65** across the 18 items and **κ = 0.83** on the E1–E4 concern bands (Landis & Koch 1977); raw item-level agreement had a **median of 95.4\%** (range **89.2–99.2\%**), and the lowest κ values (A1, A2) reflect a prevalence effect (≈ 100\% Yes) rather than disagreement. Across items, the mean weighted *Yes* rate was **93.0\%**; the weakest items concerned reporting of prompts/hyper-parameters (E3, 80.8\%) and artefact replayability (E4, 83.1\%). Two studies (1.5\%; Sedov2025, Nguyen2025) fell below the pre-specified 60\% *concern* threshold on the transparency block (E1–E4; weakest items E3/E4); both still satisfied IC1–IC3 and no central conclusion depends on them alone.  
>
> **Sensitivity analysis.** Re-running the descriptive synthesis on the peer-reviewed subset only (n = 124, Class B removed) shifted the thematic distributions by at most 2.7 percentage points (Table~\ref{tab:quality-sensitivity}); the checklist aggregates moved by at most one point (mean weighted Yes 93.0\% $\to$ 93.4\%; concern count 2 $\to$ 2), and the top-3 venue share by 2.0 points, all below the pre-specified 5-point flag threshold. No conclusion in Sections ~\ref{sec:results}–\ref{sec:discussion} depended exclusively on pre-print evidence.

---

## 5. How IC/EC align with the QA

| Criterion | Role in QA / venue |
|---|---|
| **IC1** repo-level representation | Checklist A1/A2 = 100 % expected |
| **IC2** SE objective (EO1–EO7) | A2 + B1 |
| **IC3** peer-reviewed **or** Conditions A/B | **Defines Class A vs B** |
| **EC1–EC6** | Applied **before** inclusion (PRISMA Box 9/13) — outside QA of the 130 |
| **E2** artefacts | Must be **Y** for every **Condition B** preprint (otherwise not eligible). **Condition A** preprints are **not** required to have open artefacts (citation threshold only). |

**Conditions A/B (IC3) reminder:**
- **A** — preprint **> 12 months**: **≥ 50 citations**
- **B** — preprint **≤ 12 months**: evaluated on at least one standardized, publicly available benchmark with documented evaluation protocol (e.g., SWE-bench, RepoEval, CrossCodeEval, RepoBench, or any comparable benchmark covering other repository-level tasks) **and** open reproducible artefacts (public GitHub repository with the approach source code)

---

## 6. Arithmetic checks (live)

```
CSV: 130 rows
Class A = 124, Class B = 6, Class C = 0
124 + 6 + 0 = 130
124/130 × 100 = 95.384… → 95.4
6/130  × 100 = 4.615…  → 4.6
95.4 + 4.6 + 0.0 = 100.0
S1 n = 130 − 6 = 124
PRISMA: 78 (databases) + 44 (other methods) + 8 (snowballing) = 130 ✓
Other methods: ACL Anthology 13 + OpenReview (ICLR+ICML+NeurIPS) 17 + Semantic Scholar 6 + arXiv 6 + manual venues 2 = 44 ✓
```

**Checklist (mean of the 18 weighted % in §3.3):**  
(100+100+98.8+99.2+94.6+90.4+97.3+92.7+85.8+88.1+93.1+96.5+87.7+88.5+80.8+83.1+99.2+98.1) / 18  
= **1673.9 / 18 ≈ 93.0 %** ✓

**Quality bands (E1–E4 block):** 101 + 27 + 2 = 130 ✓ · 77.7 + 20.8 + 1.5 = 100.0 ✓

**Venue share (top 3 Class A):** (22+14+18)/130 = 54/130 = 41.5 % · 54/124 = 43.5 % ✓

**Cohen’s κ (18 items):** mean **κ = 0.650120 ≈ 0.65** (substantial) ✓
**Cohen’s κ (E1–E4 bands):** P_o = 0.938462, P_e = 0.646982, **κ = 0.825679 ≈ 0.83** ✓ (almost perfect)
Both computed by `qa_cohen_kappa.py` on `qa_rater1_bands.csv` × `qa_rater2_bands.csv` (18 columns each) |

**Band source (101 / 27 / 2):** computed from checklist scoring on the **transparency block E1–E4** in the two-rater scoring worksheets — **not** from `supplementary_classification_table_with_pubtype.csv` (that CSV holds `VenueEvidence` only; it has no E1–E4 columns).

**ACL-family bridge:** 7 (ACL+Findings) + 6 (EMNLP/NAACL/LREC-COLING) = 13 = PRISMA ACL Anthology ✓

---

## 7. Provenance of reported values

| Reported value | Source |
|---|---|
| κ values (mean κ(18) = 0.65; band κ(E1–E4) = 0.83) | Computed from the deposited 18-item pre-discussion matrices (`qa_rater1_bands.csv` × `qa_rater2_bands.csv`) via `qa_cohen_kappa.py` |
| Raw item-level agreement (median 95.4 %, range 89.2–99.2 %) | Same matrices, exact agreement per item |
| Per-study quality summary | Venue-evidence (CSV) + aggregated Y/P/N checklist (no opaque score) |
| Class B (6 studies) | Admitted under IC3 Conditions A/B |
| Concern studies (Sedov2025, Nguyen2025; ASEW, E3/E4 only) | Flagged and reported; n = 130 unchanged, no post-hoc exclusion |
| Sensitivity subset S1 | Class A = 124 studies (not 130 − 8 snowballing) |

## 8. Related files

| File | Role |
|---|---|
| `prisma_flow_diagram_130.md` | PRISMA flow n = 130 (78 databases + 44 other methods + 8 snowballing) |
| `reponse_reviewer_hypotheses_A.md` | Reviewer response + glossary |
| `references.bib` | BibTeX library (methods + primary studies) |
| `../supplementary_classification_table_with_pubtype.csv` | **Source of truth** VenueEvidence (130) — **no E1–E4 columns** |
| `qa_rater1_bands.csv` | Rater 1 — **all 18 items** Y/P/N (pre-discussion) |
| `qa_rater2_bands.csv` | Rater 2 — **all 18 items** Y/P/N (pre-discussion) |
| `qa_bands_consensus.csv` | Post-discussion consensus bands (101 / 27 / 2) |
| `qa_cohen_kappa.py` | Cohen’s κ algorithm: **18 item-level** + band-level E1–E4 (docstring = full steps) |
| `qa_kappa_confusion_matrix.csv` | 3×3 contingency output |
| `qa_kappa_result.csv` | mean κ(18) + band κ summary |
| `qa_kappa_item_kappas.csv` | Per-item Y/P/N κ for **all 18 items** + mean |
| `qa_kappa_band_kappa.csv` | Band-level P_o, P_e, κ |
| **`quality_assessment_primary_studies.md`** | **This file** — QA + tab:quality + sensitivity |
