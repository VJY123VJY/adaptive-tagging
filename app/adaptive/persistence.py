import json
from pathlib import Path
from typing import Dict
from datetime import datetime

LOG_PATH = Path(__file__).resolve().parents[1] / "logs" / "adaptive_cycle.json"
THRESHOLDS_PATH = Path(__file__).resolve().parents[1] / "thresholds.json"

def append_log(record: dict):
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    LOG_PATH.write_text((LOG_PATH.read_text() + "\n" if LOG_PATH.exists() else "") + json.dumps(record))

def save_thresholds(th: Dict[str, float]):
    THRESHOLDS_PATH.parent.mkdir(parents=True, exist_ok=True)
    THRESHOLDS_PATH.write_text(json.dumps({"updated_at": datetime.utcnow().isoformat(), "thresholds": th}, indent=2))

def load_thresholds() -> Dict[str, float]:
    if not THRESHOLDS_PATH.exists():
        return {}
    j = json.loads(THRESHOLDS_PATH.read_text())
    return j.get("thresholds", {})
