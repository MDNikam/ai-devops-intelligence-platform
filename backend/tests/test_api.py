
from fastapi.testclient import TestClient
from app import main


class FakeCursor:
    def __init__(self, rows=None, row=None, rowcount=1):
        self.rows = rows or []
        self.row = row
        self.rowcount = rowcount

    def __enter__(self):
        return self

    def __exit__(self, *args):
        pass

    def execute(self, query, params=None):
        pass

    def fetchall(self):
        return self.rows

    def fetchone(self):
        return self.row


class FakeConnection:
    def __init__(self, cursor):
        self.fake_cursor = cursor

    def __enter__(self):
        return self

    def __exit__(self, *args):
        pass

    def cursor(self, cursor_factory=None):
        return self.fake_cursor


def mock_database(monkeypatch, rows=None, row=None, rowcount=1):
    fake_cursor = FakeCursor(
        rows=rows,
        row=row,
        rowcount=rowcount
    )
    monkeypatch.setattr(
        main,
        "get_connection",
        lambda: FakeConnection(fake_cursor)
    )


client = TestClient(main.app)


def test_health_check(monkeypatch):
    mock_database(monkeypatch)

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_get_tasks(monkeypatch):
    mock_database(
        monkeypatch,
        rows=[
            {
                "id": 1,
                "title": "Learn Docker",
                "completed": False
            }
        ]
    )

    response = client.get("/api/tasks")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["title"] == "Learn Docker"


def test_create_task(monkeypatch):
    mock_database(
        monkeypatch,
        row={
            "id": 2,
            "title": "Learn Kubernetes",
            "completed": False
        }
    )

    response = client.post(
        "/api/tasks",
        json={"title": "Learn Kubernetes"}
    )

    assert response.status_code == 201
    assert response.json()["title"] == "Learn Kubernetes"


def test_create_task_with_empty_title():
    response = client.post(
        "/api/tasks",
        json={"title": ""}
    )

    assert response.status_code == 422


def test_update_task(monkeypatch):
    mock_database(
        monkeypatch,
        row={
            "id": 1,
            "title": "Learn Docker",
            "completed": True
        }
    )

    response = client.patch(
        "/api/tasks/1",
        json={"completed": True}
    )

    assert response.status_code == 200
    assert response.json()["completed"] is True


def test_update_missing_task(monkeypatch):
    mock_database(monkeypatch, row=None)

    response = client.patch(
        "/api/tasks/999",
        json={"completed": True}
    )

    assert response.status_code == 404


def test_delete_task(monkeypatch):
    mock_database(monkeypatch, rowcount=1)

    response = client.delete("/api/tasks/1")

    assert response.status_code == 204


def test_delete_missing_task(monkeypatch):
    mock_database(monkeypatch, rowcount=0)

    response = client.delete("/api/tasks/999")

    assert response.status_code == 404
