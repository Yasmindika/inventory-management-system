import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pytest
from app import app


@pytest.fixture
def client():
    app.testing = True
    with app.test_client() as client:
        yield client


def test_get_inventory(client):
    response = client.get("/inventory")

    assert response.status_code == 200
    assert isinstance(response.get_json(), list)


def test_get_single_item(client):
    response = client.get("/inventory/1")

    assert response.status_code == 200
    assert response.get_json()["id"] == 1


def test_add_item(client):
    new_item = {
        "barcode": "123456789",
        "product_name": "Test Product",
        "brand": "Test Brand",
        "quantity": 5
    }

    response = client.post("/inventory", json=new_item)

    assert response.status_code == 201
    assert response.get_json()["product_name"] == "Test Product"


def test_update_item(client):
    response = client.patch("/inventory/1", json={"quantity": 50})

    assert response.status_code == 200
    assert response.get_json()["quantity"] == 50


def test_delete_item(client):
    response = client.delete("/inventory/2")

    assert response.status_code == 200