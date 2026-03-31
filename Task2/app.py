import os

from flask import Flask, jsonify
from redis import Redis

app = Flask(__name__)

redis_host = os.getenv("REDIS_HOST", "redis")
redis_port = int(os.getenv("REDIS_PORT", "6379"))
redis_client = Redis(host=redis_host, port=redis_port, decode_responses=True)


@app.route("/")
def home() -> str:
    return "Task 2: Flask + Redis with Docker Compose"


@app.route("/hits")
def hits():
    count = redis_client.incr("hits")
    return jsonify({"hits": count})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
