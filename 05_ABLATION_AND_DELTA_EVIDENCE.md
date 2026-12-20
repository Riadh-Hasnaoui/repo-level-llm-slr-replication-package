# Controlled-comparison denominators and within-paper delta evidence

This file documents how many of the 130 primary studies report an extractable controlled comparison, and how those comparisons fall into same-backbone versus cross-model strata. The figures below are those reported in the article's quantitative-synthesis methods.

## 1. Denominator

| Category | Count | Definition |
|---|---:|---|
| Reports an extractable controlled comparison | **119** | Reports a comparison against a baseline, ablation, or alternative configuration from which a delta is extractable |
| Absolute scores only | **11** | Reports only absolute metric values, with no controlled baseline |

The 11 absolute-only studies are: RepoChat, Abtahi & Azim, ArtifactSync, Relative-positional chunking (Rahman), SpecRover (Ruan), Context filtering (Sedov), AskGraph, PyCraft (Dilhara), Context Engineering for AI Agents (Mohsenimofidi), SpareCodeSearch (Nguyen), and RevMate (Olewicki).

## 2. Comparison type (of the 119 controlled comparisons)

| Type | Count | Meaning |
|---|---:|---|
| Same-backbone | **118** | The comparison holds the LLM/backbone constant and toggles a single repository-aware component, isolating its architectural contribution |
| Cross-model | **1** | The comparison is against a different external model and is treated as descriptive evidence only |

Same-backbone comparisons are the stronger evidence for an architectural contribution; external-model comparisons and absolute scores are descriptive only. The within-paper deltas are therefore reported as system-specific evidence and are not aggregated into a single effect size, because the studies differ in task, dataset, metric, baseline, and backbone.

## 3. Selection of the narrated cases

The cases narrated in the article's delta analysis were selected by an explicit rule rather than for being favourable: each is a same-backbone comparison that isolates a single repository-aware component, and the set was chosen to span the substrate, navigation, integration, and pipeline families and to include both accuracy and operational cost. Studies that report negative, null, or trade-off results are documented in `07_REPORTING_BIAS_EVIDENCE.md`.
