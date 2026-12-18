# RESULTS_AUDIT
Mode: FULL_PAPER_RUN | publication candidate

| Gate | Value | Criterion | Light |
|---|---|---|---|
| H1 null-set inflation (trees, P1-P0 bal. acc.) | 0.368 | >= 0.1 | 🟢 |
| Check 2 real-data inflation (max over UCI/OULAD trees) | 0.324 | >= 0.02 | 🟢 |
| H3 trees gain more than LR (mean gap) | 0.242 vs 0.011 | trees > LR | 🟢 |
| Null set has no signal under P0 (AUC) | see permutation_null.csv | < 0.55 | 🟢 |
| H4a leaky SHAP rank stability (null set) | 0.852 | >= 0.7 | 🟢 |
| H4b features beating SHAP null under P0 (null set) | 1 | 0 | 🔴 |

Verdict: GO-Q2-CANDIDATE (audit benchmark); GO-Q1 only if H4 also holds and the literature audit adds measured prevalence

| Claim slot | File | Column |
|---|---|---|
| R1 null-set inflation | tables/inflation_statistics.csv | gap_mean (kaggle_v1, P1, bal_acc) |
| R2 real-data inflation | tables/inflation_statistics.csv | gap_mean (uci_697/oulad, P1) |
| R3 base-paper replica | tables/base_paper_replication.csv | acc_mean (P2) |
| R4 permutation null | tables/permutation_null.csv | observed_auc, p_perm |
| R5 SHAP stability vs null | tables/shap_stability_vs_null.csv | rank_stability_spearman, n_features_above_null95 |
| R6 subgroups | tables/subgroup_P0.csv | bal_acc, auc, n |