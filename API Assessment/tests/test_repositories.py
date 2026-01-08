import pytest
from fastapi.testclient import TestClient
from app.main import app


client = TestClient(app)

def test_create_repository():
    response = client.post(
        "/repositories",
        json={
            "owner": "octocat",
            "repo_name": "Hello-World"
        }
    )

    assert response.status_code == 201
    data = response.json()

    assert "id" in data
    assert data["owner"] == "octocat"
    assert data["repo_name"] == "Hello-World"

def test_get_repository():
    create_response = client.post(
        "/repositories",
        json={
            "owner": "octocat",
            "repo_name": "Hello-World"
        }
    )

    repo_id = create_response.json()["id"]

    get_response = client.get(f"/repositories/{repo_id}")

    assert get_response.status_code == 200
    assert get_response.json()["id"] == repo_id

def test_update_repository():
    create_response = client.post(
        "/repositories",
        json={
            "owner": "octocat",
            "repo_name": "Hello-World"
        }
    )

    repo_id = create_response.json()["id"]

    update_response = client.put(f"/repositories/{repo_id}")

    assert update_response.status_code == 200
    assert update_response.json()["id"] == repo_id

def test_delete_repository():
    create_response = client.post(
        "/repositories",
        json={
            "owner": "octocat",
            "repo_name": "Hello-World"
        }
    )

    repo_id = create_response.json()["id"]

    delete_response = client.delete(f"/repositories/{repo_id}")
    assert delete_response.status_code == 204

    get_response = client.get(f"/repositories/{repo_id}")
    assert get_response.status_code == 404
