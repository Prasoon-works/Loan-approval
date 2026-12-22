import os
import streamlit as st
import pandas as pd
import requests
import math
import numpy as np
import joblib
from pathlib import Path

API_BASE = os.getenv("API_URL", "https://loan-risk-qcg2.onrender.com").rstrip("/")
API_URL = API_BASE + "/predict"
DOC_URL = API_BASE + "/predict-from-document"

BASE_DIR = Path(__file__).resolve().parent.parent
MODELS_DIR = BASE_DIR / "models"

DATA_CANDIDATES = [
    BASE_DIR / "data" / "sample_applicants.csv",
    BASE_DIR / "data" / "raw" / "application_train.csv",
]

st.set_page_config(page_title="Loan Risk Scorer", layout="wide")
st.title("🏦 Loan Approval Risk System")
st.caption("Calibrated XGBoost + cost-optimized threshold (FN=5, FP=1) + SHAP explainability")


@st.cache_data
def load_sample():
    for path in DATA_CANDIDATES:
        if path.exists():
            try:
                df = pd.read_csv(path, nrows=2000)
                drop_cols = [c for c in ["TARGET", "SK_ID_CURR"] if c in df.columns]
                return df.drop(columns=drop_cols)
            except Exception:
                continue
    return None


@st.cache_resource
def load_explainability():
    """Load preprocessor + base classifier + SHAP explainer once."""
    import shap
    pipeline = joblib.load(MODELS_DIR / "xgb_pipeline.pkl")
    preprocessor = pipeline.named_steps["preprocessor"]
    classifier = pipeline.named_steps["classifier"]
    explainer = shap.TreeExplainer(classifier)
    return preprocessor, classifier, explainer


def clean_payload(features: dict) -> dict:
    """Convert NaN/inf to None so JSON serialization works."""
    cleaned = {}
    for k, v in features.items():
        if isinstance(v, float) and (math.isnan(v) or math.isinf(v)):
            cleaned[k] = None
        else:
            cleaned[k] = v
    return cleaned


def show_result(res: dict, features_for_shap: dict = None):
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Default Probability", f"{res['default_probability']*100:.2f}%")
    col2.metric("Decision", res["decision"])
    col3.metric("Risk Band", res["risk_band"])
    col4.metric("Threshold", f"{res['threshold_used']*100:.1f}%")

    if res["decision"] == "APPROVE":
        st.success("✅ Loan APPROVED")
    else:
        st.error("❌ Loan REJECTED")

    # SHAP explanation panel
    if features_for_shap is not None:
        with st.expander("🔍 Why? Top 8 feature contributions (SHAP)"):
            try:
                preprocessor, classifier, explainer = load_explainability()
                expected_cols = list(preprocessor.feature_names_in_)
                aligned_row = {col: features_for_shap.get(col, np.nan) for col in expected_cols}
                df_row = pd.DataFrame([aligned_row])
                X_t = preprocessor.transform(df_row)
                shap_vals = explainer.shap_values(X_t)
                if isinstance(shap_vals, list):
                    shap_vals = shap_vals[0]
                shap_row = np.asarray(shap_vals).reshape(-1)
                feature_names = preprocessor.get_feature_names_out()
                top_idx = np.argsort(np.abs(shap_row))[-8:][::-1]

                chart_data = {
                    str(feature_names[i]).replace("num__", "").replace("cat__", ""): float(shap_row[i])
                    for i in top_idx
                }
                st.bar_chart(pd.DataFrame({"SHAP value": chart_data}))
                st.caption(
                    "Positive values push toward REJECT (higher default risk); "
                    "negative values push toward APPROVE."
                )
            except Exception as e:
                st.warning(f"SHAP explanation unavailable: {e}")


# ---------------- Sidebar ----------------
with st.sidebar:
    st.header("Test with a real applicant")

    if st.button("🎲 Pick random applicant"):
        df = load_sample()
        if df is None:
            st.error(
                f"Sample CSV not found. Checked: {[str(p) for p in DATA_CANDIDATES]}. "
                "Make sure data/sample_applicants.csv is committed to GitHub."
            )
        else:
            row = df.sample(1).iloc[0].to_dict()
            st.session_state["applicant"] = row

    if "applicant" in st.session_state:
        st.write("**Selected applicant summary:**")
        a = st.session_state["applicant"]
        st.write(f"Credit amount: {a.get('AMT_CREDIT', 'N/A')}")
        st.write(f"Income: {a.get('AMT_INCOME_TOTAL', 'N/A')}")
        try:
            st.write(f"Age (years): {abs(float(a.get('DAYS_BIRTH', 0))) / 365:.1f}")
        except Exception:
            st.write("Age (years): N/A")

    st.divider()

    # ---- Document upload ----
    st.header("📄 Upload payslip PDF")
    uploaded = st.file_uploader("Upload a text-based payslip PDF", type=["pdf"])
    if uploaded is not None and st.button("Score from document"):
        with st.spinner("Parsing document & scoring..."):
            files = {"file": (uploaded.name, uploaded.getvalue(), "application/pdf")}
            try:
                r = requests.post(DOC_URL, files=files, timeout=60)
                if r.status_code == 200:
                    data = r.json()
                    st.success("Fields extracted:")
                    st.json(data.get("extracted_fields", {}))
                    st.session_state["doc_result"] = data
                else:
                    st.error(f"API Error {r.status_code}: {r.text}")
            except requests.exceptions.RequestException as e:
                st.error(f"Connection error — is the API awake? {e}")

    st.divider()

    # ---- Manual applicant form (expanded ranges) ----
    st.header("🧑‍💼 Manual applicant")
    income = st.number_input(
        "Annual Income", min_value=0, max_value=1000000000, value=150000, step=10000
    )
    credit = st.number_input(
        "Loan Amount", min_value=0, max_value=1000000000, value=500000, step=10000
    )
    age = st.number_input("Age (years)", min_value=18, max_value=80, value=35)
    employed_years = st.number_input("Years Employed", min_value=0, max_value=50, value=5)
    education = st.selectbox(
        "Education",
        ["Higher education", "Secondary / secondary special", "Incomplete higher", "Lower secondary"],
    )

    if st.button("Score manual applicant"):
        features = {
            "AMT_INCOME_TOTAL": float(income),
            "AMT_CREDIT": float(credit),
            "DAYS_BIRTH": -float(age) * 365,
            "DAYS_EMPLOYED": -float(employed_years) * 365,
            "NAME_EDUCATION_TYPE": education,
        }
        with st.spinner("Scoring..."):
            try:
                r = requests.post(API_URL, json={"features": features}, timeout=60)
                if r.status_code == 200:
                    st.session_state["manual_result"] = r.json()
                    st.session_state["manual_features"] = features
                else:
                    st.error(f"API Error {r.status_code}: {r.text}")
            except requests.exceptions.RequestException as e:
                st.error(f"Connection error — is the API awake? {e}")


# ---------------- Main area ----------------
if "applicant" in st.session_state:
    if st.button("🔍 Score this applicant"):
        with st.spinner("Scoring..."):
            payload = {"features": clean_payload(st.session_state["applicant"])}
            try:
                r = requests.post(API_URL, json=payload, timeout=60)
                if r.status_code == 200:
                    st.subheader("Random applicant result")
                    show_result(r.json(), features_for_shap=st.session_state["applicant"])
                else:
                    st.error(f"API Error {r.status_code}: {r.text}")
            except requests.exceptions.RequestException as e:
                st.error(f"Connection error — is the API awake? {e}")
else:
    st.info("Use the sidebar to pick a random applicant, upload a payslip PDF, or enter an applicant manually.")

if "doc_result" in st.session_state:
    st.subheader("Document-based result")
    show_result(
        st.session_state["doc_result"],
        features_for_shap=st.session_state["doc_result"].get("extracted_fields"),
    )

if "manual_result" in st.session_state:
    st.subheader("Manual applicant result")
    show_result(
        st.session_state["manual_result"],
        features_for_shap=st.session_state.get("manual_features"),
    )