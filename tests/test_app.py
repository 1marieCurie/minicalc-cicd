import pytest
from app import app, calculate


def test_add():
    assert calculate(5, 3, "add") == 8


def test_subtract():
    assert calculate(5, 3, "subtract") == 2


def test_multiply():
    assert calculate(5, 3, "multiply") == 15


def test_divide():
    assert calculate(10, 2, "divide") == 5


def test_division_by_zero():
    with pytest.raises(ValueError):
        calculate(10, 0, "divide")


def test_invalid_operation():
    with pytest.raises(ValueError):
        calculate(5, 3, "invalid")


def test_health():
    client = app.test_client()
    response = client.get("/health")

    assert response.status_code == 200
    response_data = response.get_json()
    assert response_data is not None
    assert response_data["status"] == "ok"


def test_calculate_api():
    client = app.test_client()

    response = client.post(
        "/api/calculate",
        json={
            "a": 10,
            "b": 5,
            "operation": "multiply"
        }
    )

    assert response.status_code == 200
    response_data = response.get_json()
    assert response_data is not None
    assert response_data["result"] == 50