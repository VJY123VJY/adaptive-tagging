from pydantic import BaseModel, Field
from typing import Dict, Optional, List

class TagMetric(BaseModel):
    tag: str
    predicted_confidence: float  # model's prior confidence (0..1)
    ctr: Optional[float] = None
    approvals: Optional[int] = None
    rejections: Optional[int] = None
    samples: Optional[int] = None

class AnalyticsPayload(BaseModel):
    item_id: str
    timestamp: str
    tags: List[TagMetric]

class RLUpdateResponse(BaseModel):
    status: str
    reward_applied: float

class HealthResponse(BaseModel):
    status: str
    last_update_ts: Optional[str]
    tag_count: int
    sample_adaptations: Dict[str, float]
