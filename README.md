# DropoutLeakAudit

This repository holds the code and result tables for the article:

> Isaac, R. A., Gandhi, S. M. G., & Ayesha, A. *How much reported student-dropout accuracy survives leak-free evaluation? Oversampling leakage, explanations and intervention decisions on three public datasets.* Submitted to *Education and Information Technologies*.

The study measures how much reported performance survives when synthetic oversampling is confined to the training folds. It compares a leak-free protocol with oversampling before the train–test split, and with a replica of a published explainable-dropout pipeline. The comparison uses three public datasets, with label-permutation nulls, a SHAP permutation null and decision-level endpoints.

## Contents

| Path | What it is |
|---|---|
| `notebooks/DropoutLeakAudit_main.ipynb` | Full analysis notebook (Online Resource 2): data acquisition and audit, protocols P0–P5, five models, five seeds × five folds, permutation nulls, SHAP, subgroups, figures, base-paper replica. Section 18 holds the sensitivity analyses: SHAP null under P1, SMOTE-NC replica, nested-tuned P0 |
| `notebooks/DropoutLeakAudit_remedial.ipynb` | Analyses run on the saved outputs after the main run: H2 test, AUC vs balanced-accuracy inflation, SHAP support counts, decision-level endpoints, neighbour structure |
| `notebooks/rv_local.py` | Corrected resampled t-test (Nadeau–Bengio) and normalised alert precision, from the saved per-fold metrics |
| `results/main/` | Result tables from the full run (`aggregate_by_protocol.csv`, `inflation_statistics.csv`, `permutation_null.csv`, `shap_*.csv`, `subgroup_P0.csv`, `per_fold_seed_metrics.csv`, `base_paper_replication.csv`, `gate_dashboard.csv`) and `RESULTS_AUDIT.md` |
| `results/data_audit/` | Dataset audit (sizes, prevalence, groups) |
| `results/remedial/` | Outputs of the remedial notebook (R1–R7) |
| `results/reviewer/` | Outputs of the sensitivity analyses (RV1, RV2, RV-A, RV-B, RV-C) and `REVIEWER_AUDIT.md` |

Every number in the article is taken from these tables.

## Data

The datasets are not redistributed here. Download them from their sources:

- **UCI Predict Students' Dropout and Academic Success** (CC BY 4.0): https://doi.org/10.24432/C5MC89
- **Open University Learning Analytics Dataset** (CC BY 4.0): https://analyse.kmi.open.ac.uk/open_dataset
- **Kaggle personalised learning and adaptive education dataset, version 1:** https://www.kaggle.com/datasets/adilshamim8/personalized-learning-and-adaptive-education-dataset. Select version 1 and follow the terms on that page. The notebook checks the file's SHA-256.

## Running

The notebooks run on Google Colab (Python 3, CPU).

1. Open `notebooks/DropoutLeakAudit_main.ipynb` and set `MODE` in the first code cell. `SMOKE` and `STANDARD` are short checks. `FULL_PAPER_RUN` reproduces the article and takes about 8–9 h.
2. Run all cells. The outputs are written to `project_outputs_<MODE>/` and are checkpointed, so a re-run resumes where it stopped.
3. Run section 18 (sensitivity analyses, about 2 h) and `DropoutLeakAudit_remedial.ipynb` after the full run. They read the saved outputs.

The Kaggle file can be downloaded with Kaggle API credentials set as Colab secrets (`KAGGLE_USERNAME`, `KAGGLE_KEY`), or uploaded by hand.

## Licence

Code: MIT licence (see `LICENSE`). Result tables: CC BY 4.0.
