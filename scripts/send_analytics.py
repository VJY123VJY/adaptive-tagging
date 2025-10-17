import requests

url = "http://localhost:8000/ingest/analytics"
headers = {"x-api-key": "ADAPTIVE123", "Content-Type": "application/json"}
data = {
    "item_id": 123,
    "tags": [
        {"tag": "sports", "approvals": 5, "rejections": 2, "predicted_confidence": 0.8}
    ]
}

response = requests.post(url, headers=headers, json=data)
print(response.status_code)
print(response.json())
