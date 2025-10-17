import asyncio
from typing import Dict, Optional
from datetime import datetime
from .persistence import append_log, save_thresholds, load_thresholds

class TaggingManager:
    """
    Maintains per-tag thresholds and updates them using EMA.
    EMA formula: new_threshold = alpha * observed_confidence + (1-alpha) * prev_threshold
    We also adapt alpha based on number of samples to be more stable for low-sample tags.
    """
    def __init__(self, alpha=0.2):
        self.alpha = alpha
        self.thresholds: Dict[str, float] = load_thresholds()  # persisted thresholds
        self.last_update_ts: Optional[str] = None
        self.history = []  # simple in-memory history for reporting

    def _get_prev(self, tag: str) -> float:
        return self.thresholds.get(tag, 0.5)  # default 0.5

    def update_from_analytics(self, item_id: str, tag: str, predicted_confidence: float,
                              observed_confidence: float, reward: float, samples: int):
        prev = self._get_prev(tag)
        # dynamic alpha: more samples -> smaller alpha
        alpha = self.alpha if samples is None else max(0.05, min(self.alpha, 1.0/(1 + samples/10)))
        new_thr = alpha * observed_confidence + (1 - alpha) * prev
        self.thresholds[tag] = float(new_thr)
        self.last_update_ts = datetime.utcnow().isoformat()
        record = {
            "ts": self.last_update_ts,
            "item_id": item_id,
            "tag": tag,
            "predicted_confidence": predicted_confidence,
            "observed_confidence": observed_confidence,
            "reward": reward,
            "samples": samples,
            "prev_threshold": prev,
            "new_threshold": new_thr,
            "alpha_used": alpha
        }
        append_log(record)
        self.history.append(record)
        # persist thresholds periodically (simple)
        save_thresholds(self.thresholds)
        return record

    def get_status(self):
        return {
            "last_update_ts": self.last_update_ts,
            "tag_count": len(self.thresholds),
            "sample_adaptations": {k: self.thresholds[k] for k in list(self.thresholds)[:20]}
        }
