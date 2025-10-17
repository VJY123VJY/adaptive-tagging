import asyncio
from typing import Optional
from fastapi import FastAPI, Header, HTTPException, Depends
from app.config import settings
from app.models import AnalyticsPayload, HealthResponse
from app.adaptive.manager import TaggingManager
from app.adaptive.analytics_client import analytics_to_reward
from app.adaptive.rl_client import post_reward

app = FastAPI(title="Adaptive Tagging Service", version="1.0")

# single manager instance
manager = TaggingManager(alpha=0.2)

# -----------------------
# API key dependency
# -----------------------
def require_api_key(x_api_key: Optional[str] = Header(None)):
    """
    Raise 401 if API key is missing or invalid.
    """
    # You can either read from settings or hardcode here
    API_KEY = getattr(settings, "API_KEY", "ADAPTIVE123")
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Unauthorized")

# -----------------------
# Analytics ingestion endpoint
# -----------------------
@app.post("/ingest/analytics", dependencies=[Depends(require_api_key)])
async def ingest_analytics(payload: AnalyticsPayload):
    """
    Ingest analytics payloads from /bhiv/analytics.
    Map analytics -> reward -> update thresholds -> call RL service.
    """
    tasks = []
    results = []

    for tag_metric in payload.tags:
        # compute reward
        reward = analytics_to_reward(tag_metric)

        # observed_confidence: fallback to CTR or predicted_confidence
        samples = tag_metric.samples or (tag_metric.approvals or 0) + (tag_metric.rejections or 0) or 1
        observed_conf = ((tag_metric.approvals or 0) / samples) if samples > 0 else (tag_metric.ctr or tag_metric.predicted_confidence)

        # update local thresholds
        record = manager.update_from_analytics(
            item_id=payload.item_id,
            tag=tag_metric.tag,
            predicted_confidence=tag_metric.predicted_confidence,
            observed_confidence=observed_conf,
            reward=reward,
            samples=samples
        )

        # asynchronously post reward to RL service
        tasks.append(post_reward(tag_metric.tag, reward, context={"item_id": payload.item_id}))
        results.append(record)

    # Await all RL replies
    rl_replies = await asyncio.gather(*tasks, return_exceptions=True)

    return {"status": "ok", "updates": results, "rl_replies": rl_replies}


# -----------------------
# Health endpoint
# -----------------------
@app.get("/healthz", response_model=HealthResponse)
async def healthz():
    st = manager.get_status()
    return HealthResponse(
        status="ok",
        last_update_ts=st["last_update_ts"],
        tag_count=st["tag_count"],
        sample_adaptations=st["sample_adaptations"]
    )


# -----------------------
# Thresholds endpoint (for debugging)
# -----------------------
@app.get("/thresholds", dependencies=[Depends(require_api_key)])
def thresholds():
    return manager.thresholds
