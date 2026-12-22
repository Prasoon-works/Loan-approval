# Loan Approval Risk System

An end-to-end credit-risk scoring system with no data leakage, calibrated probabilities, a business cost-optimized decision threshold, SHAP explainability, PDF document ingestion, and an interactive underwriting UI.

> **Disclaimer:** This is a learning/portfolio project built on the public Home Credit Default Risk dataset. It is **not** a real lending system and must never be used for actual credit decisions.

## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---


## What Makes This Project Stand Out

1. **Zero Data Leakage** - Stratified 60/20/20 train/val/test split. The ColumnTransformer (imputation, scaling, one-hot encoding) is fit only on training data and saved as an artifact. Calibration is fit on the validation set, never on test.
2. **Cost-Based Threshold Optimization** - Instead of the default 0.5, the decision threshold (0.160) is chosen by minimizing a realistic business loss function: 5 * False Negatives + 1 * False Positives.
3. **Probability Calibration** - Raw XGBoost scores are not true probabilities. Platt scaling (FrozenEstimator on the validation set) cuts the Brier score from **0.1933 to 0.0679** without hurting ROC-AUC.
4. **Explainable Decisions (SHAP)** - Every score in the UI shows the top-8 SHAP feature contributions pushing the decision toward approve or reject.
5. **Document + Partial Application Support** - Upload a text-based payslip PDF or enter only 5 fields manually. Missing features are aligned to the 120 training columns and imputed, plus a hard DTI > 20 rule auto-rejects extreme applications.
6. **Production Packaging** - FastAPI backend, Streamlit frontend, Dockerfile, docker-compose, pytest suite, GitHub Actions CI, Fairness Audit, and Model Card.

## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---


## Results (Home Credit Default Risk)

Trained on 307,511 applications (120 features, ~8.07% default rate).

| Metric | Value |
|## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
|## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
|
| Validation ROC-AUC | **0.7552** |
| Test ROC-AUC | **0.7587** |
| Test PR-AUC | **0.2475** |
| Brier Score (raw to calibrated) | 0.1933 -> **0.0679** |
| Cost-optimal threshold (FN=5, FP=1) | **0.160** |
| Test cost @ 0.160 | **20,686** |
| Test confusion matrix @ 0.160 | TN=50,602, FP=5,936, FN=2,950, TP=2,015 |
| Default-class recall @ 0.160 | **40.6%** (precision 25.3%) |

### Model Comparison

| Model | Val ROC-AUC | Val PR-AUC | Notes |
|## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
|## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
|## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
|## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
|
| Logistic Regression | 0.7454 | 0.2226 | Baseline, class_weight=balanced |
| XGBoost (raw) | 0.7552 | 0.2442 | scale_pos_weight, 200 trees |
| XGBoost (calibrated) | 0.7552 | 0.2442 | Platt scaling on val set |

## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---


## Architecture

    +## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
+
    |  Streamlit UI (app/main.py)                             |
    |  - Random real applicant (sample from dataset)          |
    |  - Manual applicant form (5 core fields)                |
    |  - Upload payslip PDF -> regex extraction               |
    |  - SHAP top-8 explanation bar chart per decision        |
    +## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
+## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
--+
                                | HTTP (JSON / multipart)
    +## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
v## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
--+
    |  FastAPI Backend (api/main.py)                          |
    |  - POST /predict               (JSON features)          |
    |  - POST /predict-from-document (PDF upload)             |
    |  - GET  /health                                         |
    |  - Hard rule: DTI > 20x income -> auto REJECT           |
    +## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
+## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
--+
                                |
    +## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
v## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
--+
    |  ML Core                                                |
    |  - Preprocessing: median/constant impute, scale, OHE   |
    |  - XGBoost classifier (scale_pos_weight)                |
    |  - Platt calibration (FrozenEstimator, val set)         |
    |  - Cost-optimal threshold 0.160 (5*FN + 1*FP)           |
    |  - SHAP TreeExplainer                                   |
    +## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
+

## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---


## Project Structure

    loan-approval/
    |-- api/
    |   |-- main.py                 # FastAPI endpoints
    |   -- document_parser.py      # PDF payslip regex extractor
    |-- app/
    |   -- main.py                 # Streamlit UI
    |-- src/
    |   |-- config.py               # Paths, constants, costs
    |   |-- features/
    |   |   -- build_features.py   # Leak-free ColumnTransformer
    |   -- models/
    |       |-- train.py            # XGBoost training
    |       |-- evaluate_and_threshold.py  # Calibration + cost threshold + SHAP
    |       |-- baselines.py        # Logistic Regression baseline
    |       -- fairness_audit.py   # Approval rates by demographic groups
    |-- tests/
    |   -- test_api.py             # Pytest API tests
    |-- .github/workflows/ci.yml    # GitHub Actions CI
    |-- models/                     # Artifacts (gitignored)
    |-- data/raw/                   # CSV (gitignored)
    |-- MODEL_CARD.md               # Model card
    |-- Dockerfile
    |-- docker-compose.yml
    |-- requirements.txt
    -- README.md

## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---


## Quick Start

### Prerequisites
- Python **3.12**
- Kaggle account to download the dataset

### 1. Clone & Set Up Environment

    git clone https://github.com/Prasoon-works/Loan-approval.git
    cd Loan-approval
    python -m venv venv
    .\venv\Scripts\Activate.ps1
    pip install -r requirements.txt

### 2. Download Data
Download application_train.csv from the Home Credit Default Risk Kaggle competition and place it at:

    data/raw/application_train.csv

### 3. Train & Generate Artifacts

    python -m src.models.train
    python -m src.models.evaluate_and_threshold
    python -m src.models.baselines
    python -m src.models.fairness_audit

### 4. Run the API & UI (Two Terminals)

Terminal 1 - FastAPI:

    uvicorn api.main:app --port 8000

Terminal 2 - Streamlit:

    streamlit run app\main.py

- Swagger docs: http://localhost:8000/docs
- Health check: http://localhost:8000/health
- UI: http://localhost:8501

### 5. Run Tests

    pytest -v

### 6. Docker (Optional)

    docker compose up --build

## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---


## Key Modeling Decisions

1. **Stratified 3-way split (60/20/20)** - Validation is used for calibration + threshold selection; test is touched once at the end.
2. **Pipeline-based preprocessing** - ColumnTransformer fits only on X_train, preventing any leakage.
3. **Imbalance handling** - scale_pos_weight = neg/pos rather than SMOTE.
4. **Calibration before thresholding** - Platt scaling drops Brier score by ~65%.
5. **Threshold from business cost** - Sweeps 99 thresholds on validation to minimize 5*FN + 1*FP, landing at 0.160.
6. **Partial inputs** - Incoming features are aligned to the 120 training columns; missing ones become NaN and are imputed. Hard DTI > 20 rule guards against extreme inputs.
7. **Explainability** - shap.TreeExplainer produces per-applicant top feature contributions.

## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---


## Limitations & Honest Disclaimer

- **Learning project only** - Built on public 2016-2017 data; not a real lending system.
- **Application data only** - Uses application_train.csv (120 features).
- **ROC-AUC 0.759** is a solid baseline, not state-of-the-art.
- **Single random split** - No out-of-time validation.
- **PDF parser is regex-based** - Fails on scanned images without OCR.
- **Partial-application scoring is indicative only** - ~95% of features are imputed when using the manual form.
- **Fairness** - Basic audit provided; gaps must be investigated before real use.
- **Docker** - Requires Docker Desktop installed locally.

## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---


## Tech Stack

| Layer | Tools |
|## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
|## Live Demo

- **Streamlit UI:** https://loan-approval-main-app.streamlit.app/
- **API Swagger Docs:** https://loan-risk-qcg2.onrender.com/docs
- **API Health:** https://loan-risk-qcg2.onrender.com/health

> Note: The free-tier Render API sleeps after ~15 minutes of inactivity; the first request may take ~30 seconds to wake up.

---
|
| ML | XGBoost, scikit-learn, SHAP, pandas, numpy |
| Calibration | CalibratedClassifierCV + FrozenEstimator |
| API | FastAPI, Uvicorn, Pydantic |
| UI | Streamlit, requests |
| Documents | pypdf |
| Testing & CI | pytest, GitHub Actions |
| Ops | Docker, Docker Compose |



