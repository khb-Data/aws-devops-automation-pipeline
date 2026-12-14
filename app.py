"""Flask application for the AWS DevOps Automation Pipeline project."""

from flask import Flask, jsonify


APP_NAME = "AWS DevOps Automation Pipeline"
APP_VERSION = "0.1.0"

app = Flask(__name__)


@app.get("/")
def home():
    """Return a short introduction to the application."""
    return jsonify(
        {
            "application": APP_NAME,
            "version": APP_VERSION,
            "message": "Welcome to the AWS DevOps Automation Pipeline.",
        }
    ), 200


@app.get("/health")
def health():
    """Report whether the application can respond to requests."""
    return jsonify(
        {
            "application": APP_NAME,
            "status": "healthy",
            "version": APP_VERSION,
        }
    ), 200


@app.get("/info")
def info():
    """Return basic project information."""
    return jsonify(
        {
            "application": APP_NAME,
            "description": "A learning project for building and deploying a Flask application.",
            "version": APP_VERSION,
            "technologies": ["Python", "Flask", "Pytest"],
        }
    ), 200


if __name__ == "__main__":
    app.run(debug=True)
