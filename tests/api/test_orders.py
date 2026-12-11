import logging

import pytest
import requests

from qa_app.reporting import allure


@allure.step("POST /orders with quantity={quantity}")
def create_order(api_url, quantity):
    response = requests.post(f"{api_url}/orders", json={"quantity": quantity}, timeout=3)
    logging.info("POST /orders returned %s", response.status_code)
    return response


@pytest.mark.parametrize("quantity", [1, 10], ids=["min-valid", "max-valid"])
def test_create_order_at_valid_boundary(api_url, quantity):
    response = create_order(api_url, quantity)
    with allure.step("Verify status and calculated total"):
        assert response.status_code == 201
        assert response.json() == {"quantity": quantity, "total": quantity * 5}


@pytest.mark.parametrize(
    "quantity", [0, 11, "two", True],
    ids=["below-min", "above-max", "wrong-type", "boolean-true"],
)
def test_create_order_rejects_invalid_quantity(api_url, quantity):
    response = create_order(api_url, quantity)
    with allure.step("Verify rejection and error code"):
        assert response.status_code == 400
        assert response.json() == {"error": "invalid_quantity"}
