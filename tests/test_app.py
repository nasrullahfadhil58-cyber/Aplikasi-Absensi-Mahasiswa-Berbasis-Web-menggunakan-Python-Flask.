import pytest
from app import app
from database import get_db, init_db

@pytest.fixture()
def client(tmp_path, monkeypatch):
    import database
    monkeypatch.setattr(database, "DB_PATH", tmp_path / "test.db")
    database.init_db()
    app.config.update(TESTING=True)
    with app.test_client() as client:
        yield client

def test_dashboard_loads(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Dashboard" in response.data

def test_add_student(client):
    response = client.post("/students", data={
        "nim": "F123", "name": "Mahasiswa Contoh", "study_program": "Sistem Informasi"
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b"Mahasiswa Contoh" in response.data
