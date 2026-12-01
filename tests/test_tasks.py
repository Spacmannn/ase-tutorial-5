"""Starter tests: these expose defects but do not cover all boundary cases."""

import pytest
from fastapi.testclient import TestClient
from httpx import Response

from tasks_api.app import app

client = TestClient(app)


def ids(response: Response) -> list[int]:
    # This helper assumes a successful JSON response.
    return [task["id"] for task in response.json()]


def test_default_page_returns_first_50():
    response = client.get("/tasks")
    assert response.status_code == 200
    assert ids(response) == list(range(1, 51))


def test_second_page_returns_21_to_40():
    response = client.get("/tasks?page=2&size=20")
    assert response.status_code == 200
    assert ids(response) == list(range(21, 41))


def test_first_page_with_size_20_returns_1_to_20():
    response = client.get("/tasks?page=1&size=20")
    assert response.status_code == 200
    assert ids(response) == list(range(1, 21))


def test_third_page_returns_101_to_120():
    response = client.get("/tasks?page=3&size=50")
    assert response.status_code == 200
    assert ids(response) == list(range(101, 121))


def test_out_of_range_page_returns_empty_list():
    response = client.get("/tasks?page=4&size=50")
    assert response.status_code == 200
    assert response.json() == []


def test_page_zero_rejected():
    response = client.get("/tasks?page=0")
    assert response.status_code == 422


@pytest.mark.parametrize("size", [0, 101])
def test_size_out_of_range_rejected(size: int):
    response = client.get(f"/tasks?size={size}")
    assert response.status_code == 422
