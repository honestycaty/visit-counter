import redis
from flask import Flask, jsonify

app = Flask(__name__)

# Connect to Redis container (hostname is the service name in docker-compose)
r = redis.Redis(host="redis", port=6379, decode_responses=True)


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Visit Counter API",
        "endpoints": {
            "visit": "/visit",
            "count": "/count",
            "reset": "/reset"
        }
    })


@app.route("/visit", methods=["GET"])
def visit():
    # Increment counter in Redis
    count = r.incr("visit_count")
    return jsonify({
        "message": "Visit recorded!",
        "total_visits": count
    })


@app.route("/count", methods=["GET"])
def count():
    # Get current count from Redis
    count = r.get("visit_count") or 0
    return jsonify({
        "total_visits": int(count)
    })


@app.route("/reset", methods=["POST"])
def reset():
    # Reset counter to 0
    r.set("visit_count", 0)
    return jsonify({
        "message": "Counter reset!",
        "total_visits": 0
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
