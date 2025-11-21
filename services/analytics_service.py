from fastapi import FastAPI
import uvicorn
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="Analytics Service")

@app.post("/stats")
def get_stats(data: dict):
    """Get user analytics"""
    user_id = data.get("user_id")
    return {
        "user_id": user_id,
        "total_logins": 150,
        "api_calls": 5000,
        "error_rate": 2.5,
        "last_login": "2024-11-20",
        "avg_response_time_ms": 245
    }

@app.get("/health")
def health():
    """Health check"""
    return {"status": "healthy", "service": "analytics"}

if __name__ == "__main__":
    port = int(os.getenv("ANALYTICS_PORT", 8002))
    print(f"[Analytics Service] Running on http://localhost:{port}")
    uvicorn.run(app, host="0.0.0.0", port=port, log_level="error")