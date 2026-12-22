from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
MODELS_DIR = BASE_DIR / "models"

for _d in [RAW_DATA_DIR, PROCESSED_DATA_DIR, MODELS_DIR]:
    _d.mkdir(parents=True, exist_ok=True)

TARGET_COL = "TARGET"
ID_COL = "SK_ID_CURR"
TEST_SIZE = 0.2
VAL_SIZE = 0.2
RANDOM_STATE = 42

THRESHOLD_COST_FN = 5
THRESHOLD_COST_FP = 1
