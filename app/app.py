
from flask import Flask, jsonify
import datetime
import os

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "Docker Health Monitor is running!",
        "status": "success",
        "service": "Flask Application"
    })

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.datetime.now(
            datetime.timezone.utc
        ).isoformat()
    }), 200

@app.route("/info")
def info():
    return jsonify({
        "application": "Docker Health Monitor",
        "version": "1.0",
        "hostname": os.uname().nodename
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
