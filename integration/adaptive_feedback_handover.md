# Adaptive Feedback Handover — Final Integration

## Overview
This service ingests analytics from Ashmit's BHIV analytics endpoint, maps metrics to rewards,
updates per-tag confidence thresholds using an EMA-based algorithm, and propagates rewards to Omkar's RL service.

## Endpoints
- POST /ingest/analytics  (requires X-API-KEY header)
- GET  /healthz
- GET  /thresholds

## Files of interest
- app/adaptive/manager.py   -> EMA and adaptation logic
- app/adaptive/analytics_client.py -> mapping analytics -> reward
- app/adaptive/rl_client.py -> posts reward to RL service
- app/logs/adaptive_cycle.json -> append-only adaptation logs
- scripts/simulate_feedback.py -> simulates 25 rounds for validation
- scripts/generate_report.py -> generates reports/tagging_adaptive_curve.png

## Deployment checklist
- Ensure .env contains BHIV_ANALYTICS_URL and RL_UPDATE_URL
- Provide secure RL_API_KEY and API_KEY
- Configure orchestration so cross-agent latency test uses service DNS: Aditya -> Vijay -> Omkar -> Ashmit
- Confirm /healthz reports a non-empty adaptation state after simulated rounds

## Handover items
- Logs: app/logs/adaptive_cycle.json
- Report: reports/tagging_adaptive_curve.png
- Demo script: scripts/simulate_feedback.py
