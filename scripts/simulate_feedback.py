"""
Simulate 25 feedback rounds via BHIV + RL Core.
Run: python scripts/simulate_feedback.py
"""
import asyncio
import random
import requests
import time
from datetime import datetime
from app.config import settings

API_KEY = settings.API_KEY
INGEST_URL = f"http://{settings.HOST}:{settings.PORT}/ingest/analytics"

def make_random_tag(tag_name):
    # simulate predicted_confidence, ctr, approvals/rejections
    predicted_confidence = random.uniform(0.3, 0.95)
    ctr = max(0.0, min(1.0, random.gauss(0.2 + (predicted_confidence-0.5)/2, 0.08)))
    approvals = max(0, int(random.gauss(10 * predicted_confidence, 4)))
    rejections = max(0, int(random.gauss(5 * (1-predicted_confidence), 3)))
    samples = approvals + rejections or int(random.uniform(1, 20))
    return {
        "tag": tag_name,
        "predicted_confidence": round(predicted_confidence, 3),
        "ctr": round(ctr, 3),
        "approvals": approvals,
        "rejections": rejections,
        "samples": samples
    }

def run_simulation(rounds=25):
    for i in range(rounds):
        item_id = f"sim_item_{i}_{int(time.time())}"
        tags = [make_random_tag(f"tag_{t}") for t in range(random.randint(1,4))]
        payload = {"item_id": item_id, "timestamp": datetime.utcnow().isoformat(), "tags": tags}
        print(f"[{i+1}/{rounds}] sending payload for {item_id} with {len(tags)} tags")
        r = requests.post(INGEST_URL, json=payload, headers={"X-API-KEY": API_KEY})
        try:
            print("-> status:", r.status_code, r.json())
        except Exception as e:
            print("-> error reading response", e)
        time.sleep(0.4)  # small gap
    print("Simulation complete")

if __name__ == "__main__":
    run_simulation(25)
