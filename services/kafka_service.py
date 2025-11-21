from fastapi import FastAPI
import uvicorn
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="Kafka Service")

@app.post("/metrics")
def get_metrics(data: dict):
    """Get Kafka metrics"""
    user_id = data.get("user_id")
    return {
        "user_id": user_id,
        "cluster": "dev",
        "topics": [
            {
                "name": "user-events",
                "messages": 10000,
                "lag": 50,
                "partitions": 3
            },
            {
                "name": "payments",
                "messages": 5000,
                "lag": 10,
                "partitions": 6
            }
        ],
        "broker_count": 3,
        "health": "healthy"
    }

@app.get("/health")
def health():
    """Health check"""
    return {"status": "healthy", "service": "kafka"}

if __name__ == "__main__":
    port = int(os.getenv("KAFKA_PORT", 8003))
    print(f"[Kafka Service] Running on http://localhost:{port}")
    uvicorn.run(app, host="0.0.0.0", port=port, log_level="error")