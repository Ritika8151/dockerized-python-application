
import os
import logging
import json
from flask import Flask, request

app = Flask(__name__)

# Configure application logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@app.before_request
def log_request():
    logger.info(json.dumps({
        "event": "request_received",
        "method": request.method,
        "path": request.path
    }))


@app.route("/")
def home():
    message = os.getenv(
        "APP_MESSAGE",
        "Hello Ritika! My first Docker project"
    )
    return f"<h1>{message}</h1>"


@app.route("/health")
def health():
    return {
        "status": "healthy",
        "application": "dockerized-python-application"
    }, 200


@app.after_request
def log_response(response):
    logger.info(json.dumps({
        "event": "response_sent",
        "path": request.path,
        "status_code": response.status_code
    }))
    return response


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
