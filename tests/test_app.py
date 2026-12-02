import pytest
from app import create_app


@pytest.fixture
def client(tmp_path):
    app = create_app({"TESTING": True, "DATABASE": str(tmp_path / "test.sqlite")})
    return app.test_client()


def register_and_login(client, username="ali", password="pass1234"):
    client.post("/auth/register", data={"username": username, "password": password})
    return client.post("/auth/login", data={"username": username, "password": password},
                       follow_redirects=True)


def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json()["status"] == "ok"


def test_dashboard_requires_login(client):
    response = client.get("/")
    assert response.status_code == 302
    assert "/auth/login" in response.headers["Location"]


def test_register_and_login(client):
    response = register_and_login(client)
    assert response.status_code == 200
    assert b"Dashboard" in response.data


def test_wrong_password_rejected(client):
    client.post("/auth/register", data={"username": "ali", "password": "pass1234"})
    response = client.post("/auth/login", data={"username": "ali", "password": "bad"})
    assert b"galat" in response.data


def test_create_task_and_list(client):
    register_and_login(client)
    client.post("/tasks/create", data={"title": "Write report", "priority": "high"})
    response = client.get("/tasks/")
    assert b"Write report" in response.data


def test_dashboard_counts(client):
    register_and_login(client)
    client.post("/tasks/create", data={"title": "T1", "priority": "high"})
    client.post("/tasks/create", data={"title": "T2", "priority": "low"})
    response = client.get("/")
    assert b"<b>2</b>Total Tasks" in response.data


def test_edit_and_delete_task(client):
    register_and_login(client)
    client.post("/tasks/create", data={"title": "Old", "priority": "low"})
    client.post("/tasks/1/edit", data={"title": "New", "status": "done", "priority": "low"})
    assert b"New" in client.get("/tasks/").data
    client.post("/tasks/1/delete")
    assert b"Koi task nahi" in client.get("/tasks/").data


def test_users_cannot_see_each_others_tasks(client):
    register_and_login(client, "ali")
    client.post("/tasks/create", data={"title": "Secret", "priority": "low"})
    client.get("/auth/logout")
    register_and_login(client, "sara")
    assert b"Secret" not in client.get("/tasks/").data
