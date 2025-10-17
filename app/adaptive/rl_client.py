import httpx
from app.config import settings
from typing import Dict, Any

async def post_reward(tag: str, reward: float, context: Dict[str, Any] = None):
    payload = {
        "tag": tag,
        "reward": reward,
        "context": context or {}
    }
    headers = {"Authorization": f"Bearer {settings.RL_API_KEY}"}
    async with httpx.AsyncClient(timeout=5.0) as client:
        try:
            r = await client.post(settings.RL_UPDATE_URL, json=payload, headers=headers)
            r.raise_for_status()
            return r.json()
        except Exception as e:
            return {"status": "error", "error": str(e)}
