import httpx
import json

def test_service(name, url, payload):
    try:
        response = httpx.post(url, json=payload, timeout=5)
        print(f"✅ {name}: {response.status_code}")
        print(f"   {json.dumps(response.json(), indent=2)}\n")
        return True
    except Exception as e:
        print(f"❌ {name}: FAILED - {e}\n")
        return False

def main():
    print("🧪 Testing services...\n")
    
    payload = {"user_id": "user123"}
    services = [
        ("User", "http://localhost:8001/profile", payload),
        ("Analytics", "http://localhost:8002/stats", payload),
        ("Kafka", "http://localhost:8003/metrics", payload)
    ]
    
    results = [test_service(name, url, payload) for name, url, payload in services]
    
    print(f"📊 Results: {sum(results)}/{len(results)} working")

if __name__ == "__main__":
    main()