import subprocess
import time
import sys

def start_service(script_path):
    """Start a service and show output"""
    process = subprocess.Popen(
        [sys.executable, script_path],  # Use current Python
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )
    return process

def main():
    print("=" * 60)
    print("🚀 Starting All Microservices")
    print("=" * 60)
    print()
    
    services = [
        ("User Service", "services/user_service.py"),
        ("Analytics Service", "services/analytics_service.py"),
        ("Kafka Service", "services/kafka_service.py")
    ]
    
    processes = []
    
    for name, path in services:
        print(f"Starting {name}...")
        proc = start_service(path)
        processes.append((name, proc))
        time.sleep(2)  # Wait 2 seconds for startup
        
        # Check if process started successfully
        if proc.poll() is not None:
            # Process exited immediately - something wrong!
            stdout, stderr = proc.communicate()
            print(f" {name} FAILED TO START!")
            print(f"Error: {stderr}")
            print(f"Output: {stdout}")
            print()
    
    print()
    print("=" * 60)
    print("All Services Started!")
    print("=" * 60)
    print()
    print("Service URLs:")
    print("   • User Service:      http://localhost:8001")
    print("   • Analytics Service: http://localhost:8002")
    print("   • Kafka Service:     http://localhost:8003")
    print()
    print(" Press Ctrl+C to stop all services")
    print("=" * 60)
    print()
    
    try:
        for name, proc in processes:
            proc.wait()
    except KeyboardInterrupt:
        print()
        print("=" * 60)
        print("Stopping All Services...")
        print("=" * 60)
        for name, proc in processes:
            proc.terminate()
            print(f"   ✓ Stopped {name}")
        print()
        print("All services stopped!")

if __name__ == "__main__":
    main()