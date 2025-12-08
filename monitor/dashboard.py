from flask import Flask, render_template, jsonify
import datetime
import threading
import time
import random
import requests

app = Flask(__name__)

# Store traffic in memory
traffic_data = []
containers_list = []

def generate_sample_traffic():
    """Background thread to generate sample traffic"""
    while True:
        time.sleep(5)  # Add traffic every 5 seconds
        
        # Only add if we have less than 20 items
        if len(traffic_data) < 20:
            sample = {
                "type": random.choice(["api_request", "page_visit", "redis_query", "health_check"]),
                "source": random.choice(["webapp", "external", "monitor"]),
                "destination": random.choice(["redis", "webapp", "monitor"]),
                "timestamp": datetime.datetime.now().isoformat(),
                "message": f"Sample traffic event #{len(traffic_data) + 1}"
            }
            traffic_data.append(sample)
            print(f"Added sample traffic: {sample['type']}")

def update_containers():
    """Update container list"""
    global containers_list
    containers_list = [
        {"name": "demo-webapp", "status": "running", "port": 8080, "uptime": "2 minutes"},  # FIXED: 8000 → 8080
        {"name": "demo-redis", "status": "running", "port": 6379, "uptime": "2 minutes"},
        {"name": "traffic-monitor", "status": "running", "port": 5000, "uptime": "2 minutes"}
    ]

@app.route("/")
def index():
    """Main dashboard page"""
    return render_template("index.html")

@app.route("/api/traffic")
def get_traffic():
    """Get all traffic data"""
    return jsonify({
        "traffic": traffic_data[-20:],  # Last 20 items
        "total": len(traffic_data),
        "timestamp": datetime.datetime.now().isoformat()
    })

@app.route("/api/containers")
def get_containers():
    """Get container information"""
    update_containers()
    return jsonify({
        "containers": containers_list,
        "count": len(containers_list),
        "timestamp": datetime.datetime.now().isoformat()
    })

@app.route("/api/health")
def health():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "service": "container-security-dashboard",
        "version": "1.0",
        "timestamp": datetime.datetime.now().isoformat()
    })

@app.route("/api/add_traffic")
def add_traffic():
    """Manually add traffic entry"""
    new_traffic = {
        "type": "manual",
        "source": "dashboard",
        "destination": "all",
        "timestamp": datetime.datetime.now().isoformat(),
        "message": "Manual traffic added from dashboard"
    }
    traffic_data.append(new_traffic)
    return jsonify({
        "success": True,
        "traffic": new_traffic,
        "total_traffic": len(traffic_data)
    })

@app.route("/api/simulate_attack")
def simulate_attack():
    """Simulate a security event"""
    attack_event = {
        "type": "security_alert",
        "source": "suspicious_ip",
        "destination": "webapp",
        "timestamp": datetime.datetime.now().isoformat(),
        "message": "Port scan detected from 192.168.1.100",
        "severity": "high",
        "action": "blocked"
    }
    traffic_data.append(attack_event)
    return jsonify({
        "alert": attack_event,
        "message": "Security alert simulated",
        "total_alerts": len([t for t in traffic_data if t.get('severity') == 'high'])
    })

@app.route("/api/clear_traffic")
def clear_traffic():
    """Clear all traffic data (for testing)"""
    global traffic_data
    traffic_data.clear()
    return jsonify({
        "success": True,
        "message": "All traffic data cleared",
        "total_traffic": 0
    })

@app.route("/api/generate-traffic", methods=["POST"])
def generate_traffic():
    """Call the web app to generate test traffic"""
    try:
        # FIXED: Web app runs on port 8080
        webapp_url = "http://localhost:8080/generate-traffic"
        
        print(f"📡 [TRAFFIC] Calling web app: {webapp_url}")
        response = requests.post(webapp_url, timeout=5)
        
        if response.status_code == 200:
            webapp_data = response.json()
            
            # Add a summary to our dashboard
            dashboard_event = {
                "type": "traffic_generation",
                "source": "dashboard",
                "destination": "webapp",
                "timestamp": datetime.datetime.now().isoformat(),
                "message": f"Generated {webapp_data.get('total_events', 1)} traffic events via web app",
                "webapp_response": webapp_data.get("message", "Traffic generated"),
                "severity": "info"
            }
            traffic_data.append(dashboard_event)
            
            print(f"✅ [TRAFFIC] Success! Added dashboard event")
            
            return jsonify({
                "success": True,
                "message": "Traffic generation successful",
                "webapp_response": webapp_data,
                "dashboard_event": dashboard_event
            })
        else:
            print(f"❌ [TRAFFIC] Web app error: {response.status_code}")
            return jsonify({
                "success": False,
                "error": f"Web app returned status {response.status_code}",
                "message": "Could not generate traffic. Make sure web app is running."
            }), 400
            
    except requests.exceptions.ConnectionError:
        print(f"❌ [TRAFFIC] Connection refused to web app")
        return jsonify({
            "success": False,
            "error": "Connection refused",
            "message": "Could not generate traffic. Make sure web app is running on port 8080."
        }), 400
    except Exception as e:
        print(f"❌ [TRAFFIC] Exception: {str(e)}")
        return jsonify({
            "success": False,
            "error": str(e),
            "message": "Could not generate traffic. Make sure web app is running."
        }), 500

if __name__ == "__main__":
    print("=" * 60)
    print("🚀 CONTAINER SECURITY DASHBOARD")
    print("📊 URL: http://localhost:5000")
    print("🏥 Health: http://localhost:5000/api/health")
    print("📡 Traffic Generation: POST http://localhost:5000/api/generate-traffic")
    print("🌐 Web App: http://localhost:8080")  # FIXED: 8000 → 8080
    print("=" * 60)
    
    # Add initial traffic samples
    initial_traffic = [
        {
            "type": "system_start",
            "source": "monitor",
            "destination": "all",
            "timestamp": datetime.datetime.now().isoformat(),
            "message": "Security dashboard started successfully"
        },
        {
            "type": "redis_connection",
            "source": "webapp",
            "destination": "redis",
            "timestamp": datetime.datetime.now().isoformat(),
            "message": "Web app connected to Redis"
        }
    ]
    traffic_data.extend(initial_traffic)
    
    # Update containers list
    update_containers()
    
    # Start background thread for sample traffic
    sample_thread = threading.Thread(target=generate_sample_traffic, daemon=True)
    sample_thread.start()
    
    print(f"📡 Starting with {len(traffic_data)} initial traffic events")
    print(f"🐳 Monitoring {len(containers_list)} containers")
    print("✅ Ready! Open http://localhost:5000 in your browser")
    print("✅ Web app running on http://localhost:8080")  # FIXED: 8000 → 8080
    
    app.run(host="0.0.0.0", port=5000, debug=False)