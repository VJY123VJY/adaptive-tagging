"""
Generates reports/tagging_adaptive_curve.png using manager history stored in logs.
Run after simulation to create the Day 2 visualization.
"""
import json
from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
from datetime import datetime

LOG_PATH = Path(__file__).resolve().parents[1] / "app" / "logs" / "adaptive_cycle.json"
OUT = Path(__file__).resolve().parents[1] / "reports" / "tagging_adaptive_curve.png"

def read_logs():
    if not LOG_PATH.exists():
        raise FileNotFoundError("Log not found at: " + str(LOG_PATH))
    lines = LOG_PATH.read_text().strip().splitlines()
    records = [json.loads(l) for l in lines if l.strip()]
    return records

def build_plot():
    recs = read_logs()
    df = pd.DataFrame(recs)
    # convert ts to datetime
    df['ts'] = pd.to_datetime(df['ts'])
    # group by tag and plot threshold history
    tags = df['tag'].unique()[:6]  # limit to 6 for clarity
    plt.figure(figsize=(10,6))
    for tag in tags:
        sub = df[df['tag']==tag].sort_values('ts')
        plt.plot(sub['ts'], sub['new_threshold'], marker='o', label=tag)
    plt.xlabel('Time')
    plt.ylabel('Threshold (EMA)')
    plt.title('Tagging Adaptive Thresholds Over Time')
    plt.legend()
    plt.tight_layout()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(OUT)
    print("Saved plot to", OUT)

if __name__ == "__main__":
    build_plot()
