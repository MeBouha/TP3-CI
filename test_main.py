"""Tests unitaires de l'application FastAPI."""

from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_soustraction():
    """Vérifie que la soustraction renvoie le bon résultat."""
    response = client.get("/soustraction", params={"a": 10, "b": 4})

    assert response.status_code == 200
    assert response.json() == {"result a-b=": 6, "developer": "Dev1"}


def test_root():
    """Vérifie que la racine répond."""
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"message": "it works !"}


def test_addition():
    """Vérifie l'addition."""
    response = client.get("/addition", params={"a": 2, "b": 3})

    assert response.status_code == 200
    assert response.json() == {"result a+b=": 5, "developer": "Dev1"}


def test_multiply():
    """Vérifie la multiplication."""
    response = client.post("/multiply", params={"a": 4, "b": 5})

    assert response.status_code == 200
    assert response.json() == {"result a*b=": 20, "developer": "Dev2"}


def test_divide():
    """Vérifie la division."""
    response = client.post("/divide", params={"a": 10, "b": 2})

    assert response.status_code == 200
    assert response.json() == {"result a/b=": 5.0, "developer": "Leader"}


def test_divide_by_zero():
    """Vérifie le refus d'une division par zéro."""
    response = client.post("/divide", params={"a": 10, "b": 0})

    assert response.status_code == 200
    assert response.json() == {"error": "Division by zero is not allowed"}


def test_delete():
    """Vérifie la suppression."""
    response = client.delete("/remove/7")

    assert response.status_code == 200
    assert response.json() == {"message": "Item 7 deleted successfully"}


def test_update():
    """Vérifie la mise à jour."""
    response = client.put("/update/7", params={"name": "test"})

    assert response.status_code == 200
    assert response.json() == {
        "message": "Item 7 updated successfully",
        "new_name": "test",
    }
