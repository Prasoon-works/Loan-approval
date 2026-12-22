# Model Card — Loan Approval Risk System

## Model Details
- **Type:** XGBoost binary classifier wrapped in a scikit-learn Pipeline, Platt-calibrated via `FrozenEstimator`.
- **Version:** 1.1.0
- **Trained on:** Home Credit Default Risk `application_train.csv` (307,511 rows, 120 features).
- **Target:** `TARGET` (1 = default). Positive rate ≈ 8.07%.
- **Training split:** Stratified 60/20/20 train/val/test.

## Intended Use
- **Intended:** Educational / portfolio demonstration of an end-to-end credit-risk pipeline.
- **Not intended:** Real credit decisions, regulatory reporting, or production lending.

## Metrics (Test set, threshold 0.160)
- ROC-AUC: 0.7587
- PR-AUC: 0.2475
- Brier (calibrated): 0.0679
- Confusion: TN=50,602 · FP=5,936 · FN=2,950 · TP=2,015
- Cost @ FN=5, FP=1: 20,686

## Decision Threshold
Chosen by minimizing `5·FN + 1·FP` on the validation set → **0.160**. Assumes approving a defaulter costs 5× rejecting a good customer.

## Fairness Audit
See `models/fairness_audit.json`. Approval rates and AUCs are reported by `CODE_GENDER`, `NAME_EDUCATION_TYPE`, and `FLAG_OWN_CAR`. Any material gaps should be investigated before any real-world use.

## Limitations
- Single random split; no out-of-time validation.
- Only application-level features (no bureau/installment history).
- Regex PDF parser works only on text-based payslips.
- Partial-input scoring relies on median imputation for ~95% of features.
- Not a substitute for human underwriting or regulatory review.
