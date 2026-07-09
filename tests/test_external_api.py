import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from unittest.mock import patch
from api import get_product_by_barcode


@patch("api.requests.get")
def test_get_product_by_barcode_success(mock_get):
    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = {
        "status": 1,
        "product": {
            "product_name": "Organic Almond Milk",
            "brands": "Silk",
            "ingredients_text": "Filtered water, almonds"
        }
    }

    product = get_product_by_barcode("737628064502")

    assert product["product_name"] == "Organic Almond Milk"
    assert product["brand"] == "Silk"
    assert product["ingredients"] == "Filtered water, almonds"


@patch("api.requests.get")
def test_get_product_not_found(mock_get):
    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = {
        "status": 0
    }

    product = get_product_by_barcode("000000")

    assert product is None