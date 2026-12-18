# REVIEWER_AUDIT (RV-A, RV-B, RV-C)
Date: 2026-12-16 16:34; FULL profile; writes only to reviewer/; run time 116.2 min

RV-A SHAP permutation null under P1 (permute labels, SMOTE all rows, 80/20 split, LightGBM TreeSHAP), 50 null draws per dataset.
  dataset protocol null_protocol  n_features  n_above_null95  expected_by_chance  p_at_least_observed_by_chance  null_mean_total_importance  real_mean_total_importance
kaggle_v1       P1            P1          26               0                1.30                            1.0                      4.3308                      4.3265
  uci_697       P1            P1         246              37               12.30                            0.0                      4.5997                     16.8352
    oulad       P1            P1          55              17                2.75                            0.0                      4.5010                      5.7531

RV-B base-paper replica with SMOTE-NC on raw features, then encoding, RFE, grid search and an 80/20 split (Kaggle v1).
model  acc_mean  acc_std  bal_acc_mean  bal_acc_std  auc_mean  auc_std  prec_mean  prec_std  rec_mean  rec_std  test_pos_share_mean  test_pos_share_std  reported_acc
   RF    0.7623   0.0089        0.7623       0.0089    0.8409   0.0102     0.7510    0.0074    0.7850   0.0129                  0.5                 0.0         0.788
  XGB    0.8098   0.0059        0.8098       0.0059    0.8856   0.0075     0.7911    0.0048    0.8418   0.0101                  0.5                 0.0         0.800

RV-C leak-free P0 with nested tuning (RandomizedSearchCV, 6 iterations, inner 3-fold, balanced accuracy), seeds 0-1.
  dataset model  tuned_p0_bal_acc  tuned_p0_auc  n_seeds  untuned_p0_bal_acc  untuned_p0_auc  untuned_p1_bal_acc  untuned_p1_auc  inflation_vs_tuned_p0_bal_acc  inflation_vs_tuned_p0_auc
kaggle_v1  LGBM            0.5012        0.4919        2              0.4996          0.4908              0.8678          0.8869                         0.3666                     0.3950
kaggle_v1    LR            0.5048        0.5003        2              0.5056          0.5020              0.5226          0.5301                         0.0178                     0.0298
kaggle_v1    RF            0.5001        0.4932        2              0.5000          0.4901              0.8874          0.9371                         0.3873                     0.4439
kaggle_v1   XGB            0.5023        0.4908        2              0.5001          0.4880              0.8682          0.8859                         0.3659                     0.3951
    oulad  LGBM            0.5647        0.6964        2              0.5622          0.6963              0.8846          0.9349                         0.3199                     0.2385
    oulad    LR            0.6525        0.7023        2              0.6531          0.7027              0.6598          0.7147                         0.0073                     0.0124
    oulad    RF            0.6257        0.7037        2              0.5774          0.6961              0.8958          0.9574                         0.2701                     0.2537
    oulad   XGB            0.5822        0.6986        2              0.5619          0.6992              0.8855          0.9356                         0.3033                     0.2370
  uci_697  LGBM            0.8981        0.9524        2              0.8947          0.9499              0.9240          0.9701                         0.0259                     0.0177
  uci_697    LR            0.8980        0.9486        2              0.8956          0.9480              0.9059          0.9573                         0.0079                     0.0087
  uci_697    RF            0.8935        0.9517        2              0.8955          0.9520              0.9232          0.9722                         0.0297                     0.0205
  uci_697   XGB            0.8955        0.9515        2              0.8949          0.9507              0.9239          0.9705                         0.0284                     0.0190

missing outputs: none