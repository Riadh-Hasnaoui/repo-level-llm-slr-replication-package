# Reporting-bias evidence: negative, null, and trade-off results

Self-reported deltas can be favourably selective, so this file records the documented negative, null, and trade-off results in the corpus. **At least 51 of the 130 studies document such a result**, amounting to more than 60 individual results, falling into six recurring categories. This is stated as a lower bound.

## Categories of adverse result

**1. Metric-direction conflicts** — accuracy rises while a complementary metric falls. Example: CatCoder reports lower Java and Rust CodeBLEU while compile and pass rates improve (CodeBLEU −0.01 Java, −0.02 Rust). ToolGen: functional metrics up while CodeBLEU and edit similarity fall slightly.

**2. Null-by-construction metrics** — a metric cannot move because the ablated stage does not determine it. Example: the EasyLink reranker leaves recall-at-ten unchanged; TRACE SPR 100 vs 100 (a ceiling).

**3. Metric saturation** — a near-perfect baseline compresses the observable effect. Example: KTester reaches 100 % against 97.82 %. FastCoder Pass@1 27.01 vs 27.01 (delta 0).

**4. Backbone and scale dependence** — a gain that is large on a strong model collapses on a weak one. Examples: OpenHands +2.2 points on GPT-3.5 versus +50.3 on GPT-4o; CodexGraph reports five metrics negative on a single backbone.

**5. Cost–quality trade-offs** — a mechanism exchanges accuracy for efficiency or vice versa. Example: SECRET accepts a two-to-three percent retrieval-quality loss for a 97.2 % latency reduction; agentic pipelines raise token and monetary cost.

**6. First-party declarations of limitation** — an empirical study of retrieval-augmented code generation reports retrieval cost as intolerable in practice.

## Additional documented null or negative cells

Representative examples across the corpus: InlineCoder RepoExec EM 0.00; RETE plausible patches 31 vs 31 (delta 0); LongCodeZip Qwen RepoQA +1.2; Repoformer EM +0.50 to +1.32; UniXcoder EM generation 0.00; LiSSA CoT F2 −0.001; ChatUniTest Cli −7.5 and Ecommerce −10.0; FixDeps Gemini Pro −6; SECRET all six retrieval metrics −0.8 % to −3.1 %; KG-CodeGen vs CodexGraph −2.57; Microservice localization Recall@10 0.00.

These results are reported because documenting them is what supports a defensible reading of the quantitative synthesis: the reported gains are system-specific and subject to metric choice, backbone capability, and operational cost.
