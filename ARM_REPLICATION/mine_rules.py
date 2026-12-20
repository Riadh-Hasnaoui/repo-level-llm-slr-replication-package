"""Association rule mining for the repository-level study corpus.
Dr.ing Riadh Hasnaoui et al.,
Replication script. One transaction per study, ONE label per dimension.
Task and navigation families are derived from their categories, so a category
and its own parent family are never placed in the same transaction. The two
levels are mined separately:

  * category level : task category, navigation category, pipeline class
  * family level   : task family, navigation family, pipeline class

FP-Growth (mlxtend), minimum support 5 studies, confidence >= 70 %, lift > 1.2.
Only rules with one label in the antecedent and one in the consequent are kept.

Outputs
  Association_mine_rules_output.csv  rules passing all thresholds (column `level`)
  Association_mine_counts.csv        counts after each filtering step, per level
  Association_run_info.txt           software versions, SHA-256 of the input
"""

import csv
import hashlib
import inspect
import platform

import mlxtend
import pandas as pd
from mlxtend.frequent_patterns import association_rules, fpgrowth
from mlxtend.preprocessing import TransactionEncoder

INPUT_CSV = "studies.csv"
OUTPUT_CSV = "Association_mine_rules_output.csv"
COUNTS_CSV = "Association_mine_counts.csv"
INFO_TXT = "Association_run_info.txt"
CORPUS_SIZE = 130
MIN_COUNT = 5            # >= 5 studies (3.8 %)
MIN_CONFIDENCE = 0.70
MIN_LIFT = 1.20          # strictly greater than

NAV_FAMILY = {
    "N1": "NF_SinglePassRetrieval",
    "N2": "NF_StructuredStagedDependencyAware",
    "N6": "NF_StructuredStagedDependencyAware",
    "N11": "NF_StructuredStagedDependencyAware",
    "N15": "NF_StructuredStagedDependencyAware",
    "N17": "NF_StructuredStagedDependencyAware",
    "N18": "NF_StructuredStagedDependencyAware",
    "N3": "NF_FeedbackQueryEnhancementFusionRefinementAdaptiveSelection",
    "N5": "NF_FeedbackQueryEnhancementFusionRefinementAdaptiveSelection",
    "N7": "NF_FeedbackQueryEnhancementFusionRefinementAdaptiveSelection",
    "N8": "NF_FeedbackQueryEnhancementFusionRefinementAdaptiveSelection",
    "N9": "NF_FeedbackQueryEnhancementFusionRefinementAdaptiveSelection",
    "N10": "NF_FeedbackQueryEnhancementFusionRefinementAdaptiveSelection",
    "N12": "NF_FeedbackQueryEnhancementFusionRefinementAdaptiveSelection",
    "N13": "NF_FeedbackQueryEnhancementFusionRefinementAdaptiveSelection",
    "N4": "NF_AgenticSearchPolicyExploration",
    "N14": "NF_AgenticSearchPolicyExploration",
    "N16": "NF_AgenticSearchPolicyExploration",
}

TASK_FAMILY = {
    "T1": "TF_GenerationCentric",
    "T3": "TF_GenerationCentric",
    "T12": "TF_GenerationCentric",
    "T17": "TF_GenerationCentric",
    "T21": "TF_GenerationCentric",
    "T2": "TF_IssueResolutionRepairLocalizationRevision",
    "T8": "TF_IssueResolutionRepairLocalizationRevision",
    "T13": "TF_IssueResolutionRepairLocalizationRevision",
    "T14": "TF_IssueResolutionRepairLocalizationRevision",
    "T20": "TF_IssueResolutionRepairLocalizationRevision",
    "T26": "TF_IssueResolutionRepairLocalizationRevision",
    "T27": "TF_IssueResolutionRepairLocalizationRevision",
    "T6": "TF_TestingTestMaintenance",
    "T18": "TF_TestingTestMaintenance",
    "T24": "TF_TestingTestMaintenance",
    "T4": "TF_ComprehensionSearchTraceabilityReviewImpactAnalysis",
    "T7": "TF_ComprehensionSearchTraceabilityReviewImpactAnalysis",
    "T9": "TF_ComprehensionSearchTraceabilityReviewImpactAnalysis",
    "T11": "TF_ComprehensionSearchTraceabilityReviewImpactAnalysis",
    "T15": "TF_ComprehensionSearchTraceabilityReviewImpactAnalysis",
    "T5": "TF_TransformationRefactoringSynchronizationUnifiedEngineering",
    "T10": "TF_TransformationRefactoringSynchronizationUnifiedEngineering",
    "T16": "TF_TransformationRefactoringSynchronizationUnifiedEngineering",
    "T19": "TF_TransformationRefactoringSynchronizationUnifiedEngineering",
    "T22": "TF_TransformationRefactoringSynchronizationUnifiedEngineering",
    "T23": "TF_TransformationRefactoringSynchronizationUnifiedEngineering",
    "T25": "TF_TransformationRefactoringSynchronizationUnifiedEngineering",
}


def load_studies(path):
    with open(path, newline="", encoding="utf-8") as file:
        studies = [row for row in csv.DictReader(file) if row["system_id"].strip()]
    if len(studies) != CORPUS_SIZE:
        raise ValueError(f"Expected {CORPUS_SIZE} studies, found {len(studies)}")
    return studies


def build_levels(studies):
    """Return {level name: list of transactions}; one label per dimension."""
    levels = {"category": [], "family": []}
    for study in studies:
        task = study["task_category"].strip()
        navigation = study["nav_category"].strip()
        pipeline = study["pipeline_class"].strip()
        if task not in TASK_FAMILY:
            raise ValueError(f"No task family for {task}")
        if navigation not in NAV_FAMILY:
            raise ValueError(f"No navigation family for {navigation}")
        levels["category"].append([task, navigation, pipeline])
        levels["family"].append([TASK_FAMILY[task], NAV_FAMILY[navigation], pipeline])
    return levels


def mine_rules(transactions):
    n = len(transactions)
    encoder = TransactionEncoder()
    binary = pd.DataFrame(
        encoder.fit(transactions).transform(transactions),
        columns=encoder.columns_,
    )
    # (MIN_COUNT - 0.5) / n avoids losing itemsets at exactly 5 studies through
    # floating-point rounding of 5/130; an exact study-count filter follows.
    itemsets = fpgrowth(binary, min_support=(MIN_COUNT - 0.5) / n, use_colnames=True)
    itemsets["count"] = (itemsets["support"] * n).round().astype(int)
    itemsets = itemsets[itemsets["count"] >= MIN_COUNT].reset_index(drop=True)
    if itemsets.empty:
        raise ValueError("No frequent itemsets found")

    arguments = {"metric": "confidence", "min_threshold": MIN_CONFIDENCE - 1e-9}
    if "num_itemsets" in inspect.signature(association_rules).parameters:
        arguments["num_itemsets"] = n
    rules = association_rules(itemsets, **arguments)
    rules = rules[rules["confidence"] >= MIN_CONFIDENCE - 1e-9]
    counts = {"n_studies": n, "n_frequent_itemsets": len(itemsets),
              "n_rules_confidence": len(rules)}

    rules = rules[rules["lift"] > MIN_LIFT]
    counts["n_rules_lift"] = len(rules)
    rules = rules[rules["consequents"].apply(len).eq(1)]
    counts["n_rules_single_consequent"] = len(rules)
    rules = rules[rules["antecedents"].apply(len).eq(1)].copy()
    counts["n_rules_1_to_1"] = len(rules)

    rules["support_n"] = (rules["support"] * n).round().astype(int)
    rules["support_pct"] = (rules["support"] * 100).round(1)
    rules["confidence_pct"] = (rules["confidence"] * 100).round(1)
    rules["lift"] = rules["lift"].round(2)
    rules["antecedent"] = rules["antecedents"].apply(lambda s: ", ".join(sorted(s)))
    rules["consequent"] = rules["consequents"].apply(lambda s: ", ".join(sorted(s)))
    rules = rules.sort_values(["lift", "support_n", "antecedent"],
                              ascending=[False, False, True]).reset_index(drop=True)
    return rules, counts


def sha256(path):
    with open(path, "rb") as file:
        return hashlib.sha256(file.read()).hexdigest()


def main():
    studies = load_studies(INPUT_CSV)
    all_rules, all_counts = [], []
    for level, transactions in build_levels(studies).items():
        rules, counts = mine_rules(transactions)
        rules.insert(0, "level", level)
        all_rules.append(rules[["level", "antecedent", "consequent", "support_n",
                                "support_pct", "confidence_pct", "lift"]])
        all_counts.append({"level": level, **counts})
        print(f"\n== {level} level == {counts}")
        print(all_rules[-1].drop(columns="level").to_string(index=False))

    pd.concat(all_rules).to_csv(OUTPUT_CSV, index=False, encoding="utf-8")
    pd.DataFrame(all_counts).to_csv(COUNTS_CSV, index=False, encoding="utf-8")
    with open(INFO_TXT, "w", encoding="utf-8") as file:
        file.write(f"python   {platform.python_version()}\n")
        file.write(f"pandas   {pd.__version__}\n")
        file.write(f"mlxtend  {mlxtend.__version__}\n")
        file.write(f"input    {INPUT_CSV} sha256={sha256(INPUT_CSV)}\n")
        file.write(f"min_count={MIN_COUNT} min_confidence={MIN_CONFIDENCE} "
                   f"min_lift>{MIN_LIFT}\n")
    print(f"\nResults written to: {OUTPUT_CSV}, {COUNTS_CSV}, {INFO_TXT}")


if __name__ == "__main__":
    main()
