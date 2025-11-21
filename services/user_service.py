from fastapi import FastAPI
import uvicorn
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="User Service")

# Simple user database
USERS = {
    "user123": {
        "name": "Guri Singh",
        "email": "guri@cba.com.au",
        "role": "Data Engineer",
        "team": "Platform Engineering"
    },
    "user456": {
        "name": "Jane Doe",
        "email": "jane@cba.com.au",
        "role": "Software Engineer",
        "team": "Backend"
    }
}

@app.post("/profile")
def get_profile(data: dict):
    """Get user profile"""
    user_id = data.get("user_id")
    user = USERS.get(user_id)
    if not user:
        return {"error": "User not found"}
    return user

@app.get("/health")
def health():
    """Health check"""
    return {"status": "healthy", "service": "user"}

if __name__ == "__main__":
    port = int(os.getenv("USER_PORT", 8001))
    print(f"[User Service] Running on http://localhost:{port}")
    uvicorn.run(app, host="0.0.0.0", port=port, log_level="error")