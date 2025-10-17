from app.models import TagMetric
from typing import Dict

def analytics_to_reward(tag_metric: TagMetric) -> float:
    """
    Convert analytics signals to a reward in [-1, 1].
    Simple rule:
      - high CTR and more approvals -> positive reward
      - high rejections -> negative reward
      - normalized and clamped
    """
    # defaults
    ctr = tag_metric.ctr or 0.0
    approvals = tag_metric.approvals or 0
    rejections = tag_metric.rejections or 0
    samples = tag_metric.samples or (approvals + rejections) or 1

    approval_rate = approvals / samples
    rejection_rate = rejections / samples

    # base reward from CTR (map CTR [0,1] -> [-0.5, +0.5])
    base = max(-0.5, min(0.5, ctr - 0.1))  # small negative if CTR low

    # add approval - rejection influence
    signal = (approval_rate - rejection_rate) * 0.8

    reward = base + signal
    # clamp
    reward = max(-1.0, min(1.0, reward))
    return float(reward)
