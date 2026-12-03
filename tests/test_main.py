from fastapi.testclient import TestClient

from app.main import METHALI, app

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["total"] == len(METHALI)


def test_random_has_all_fields():
    response = client.get("/random")
    assert response.status_code == 200
    assert {"id", "swahili", "english", "meaning"} <= response.json().keys()


def test_random_comes_from_dataset():
    valid_ids = {m["id"] for m in METHALI}
    for _ in range(20):
        assert client.get("/random").json()["id"] in valid_ids


def test_dataset_ids_are_unique():
    ids = [m["id"] for m in METHALI]
    assert len(ids) == len(set(ids))


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}