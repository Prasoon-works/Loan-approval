import requests

API = "http://localhost:8000"

def test_health():
    r = requests.get(f"{API}/health", timeout=5)
    assert r.status_code == 200
    assert r.json()["status"] == "ok"

def test_predict_approve():
    payload = {"features": {
        "AMT_INCOME_TOTAL": 200000,
        "AMT_CREDIT": 300000,
        "DAYS_BIRTH": -35 * 365,
        "DAYS_EMPLOYED": -5 * 365,
        "NAME_EDUCATION_TYPE": "Higher education",
    }}
    r = requests.post(f"{API}/predict", json=payload, timeout=10)
    assert r.status_code == 200
    body = r.json()
    assert body["decision"] in ("APPROVE", "REJECT")
    assert 0 <= body["default_probability"] <= 1

def test_predict_extreme_dti_rejected():
    payload = {"features": {
        "AMT_INCOME_TOTAL": 500,
        "AMT_CREDIT": 100000000,
    }}
    r = requests.post(f"{API}/predict", json=payload, timeout=10)
    assert r.status_code == 200
    assert r.json()["decision"] == "REJECT"
