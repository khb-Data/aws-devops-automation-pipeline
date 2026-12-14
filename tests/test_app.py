"""Unit tests for the Flask application endpoints."""

import pytest

from app import APP_NAME, APP_VERSION, app


@pytest.fixture
def client():
    """Provide a Flask test client without starting a web server."""
    app.config.update(TESTING=True)
    with app.test_client() as test_client:
        yield test_client


def test_home_returns_application_details(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.is_json
    assert response.get_json() == {
        "application": APP_NAME,
        "version": APP_VERSION,
        "message": "Welcome to the AWS DevOps Automation Pipeline.",
    }


def test_health_returns_healthy_status(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.is_json
    assert response.get_json() == {
        "application": APP_NAME,
        "status": "healthy",
        "version": APP_VERSION,
    }


def test_info_returns_project_information(client):
    response = client.get("/info")

    assert response.status_code == 200
    assert response.is_json
    assert response.get_json() == {
        "application": APP_NAME,
        "description": "A learning project for building and deploying a Flask application.",
        "version": APP_VERSION,
        "technologies": ["Python", "Flask", "Pytest"],
    }


def test_unknown_route_returns_not_found(client):
    response = client.get("/route-that-does-not-exist")

    assert response.status_code == 404
