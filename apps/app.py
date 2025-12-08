from flask import Flask, jsonify
import datetime  # ADD THIS IMPORT

app = Flask(__name__)

@app.route("/")
def home():
    return "TEST APP WORKING"

@app.route("/generate-traffic", methods=["POST"])
def generate():
    print("✅ Web app: Received traffic generation request")
    return jsonify({
        "status": "SUCCESS", 
        "test": "yes",
        "message": "Traffic generated successfully",
        "total_events": 5,
        "timestamp": datetime.datetime.now().isoformat()
    })

if __name__ == "__main__":
    print("Starting on port 8080")  # CHANGED from 8000 to 8080
    app.run(port=8080, debug=False)  # CHANGED from 8000 to 8080