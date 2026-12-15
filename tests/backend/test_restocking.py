"""
Tests for restocking API endpoints.
"""
from datetime import datetime, timedelta

import pytest

import main


@pytest.fixture(autouse=True)
def reset_restock_orders():
    """Submitted restock orders are module-level state; isolate each test."""
    main.restock_orders.clear()
    main.restock_order_counter = 0
    yield
    main.restock_orders.clear()
    main.restock_order_counter = 0


def get_candidates(client):
    response = client.get("/api/restocking/candidates")
    assert response.status_code == 200
    return response.json()


class TestRestockCandidates:
    """Test suite for the restocking candidates endpoint."""

    def test_get_all_candidates(self, client):
        """Test getting restock candidates with the expected structure."""
        data = get_candidates(client)
        assert isinstance(data, list)
        assert len(data) > 0

        for candidate in data:
            for field in ["sku", "name", "category", "current_stock", "forecasted_demand",
                          "trend", "recommended_qty", "unit_cost", "line_cost", "lead_time_days"]:
                assert field in candidate
            assert isinstance(candidate["recommended_qty"], int)
            assert isinstance(candidate["lead_time_days"], int)
            assert candidate["lead_time_days"] > 0

    def test_candidates_sorted_by_gap(self, client):
        """Test that candidates are ranked by demand gap, largest first."""
        data = get_candidates(client)
        gaps = [c["recommended_qty"] for c in data]
        assert gaps == sorted(gaps, reverse=True)

    def test_candidates_gap_calculation(self, client):
        """Test that recommended quantity and line cost are derived correctly."""
        for candidate in get_candidates(client):
            assert candidate["recommended_qty"] == candidate["forecasted_demand"] - candidate["current_stock"]
            assert candidate["recommended_qty"] > 0
            assert abs(candidate["line_cost"] - candidate["recommended_qty"] * candidate["unit_cost"]) < 0.01

    def test_candidates_exclude_fully_stocked_items(self, client):
        """Test that items whose stock covers the forecast are not recommended."""
        # PSU-501 has 420 on hand against a forecast of 252
        skus = [c["sku"] for c in get_candidates(client)]
        assert "PSU-501" not in skus

    def test_candidates_lead_time_by_category(self, client):
        """Test that lead time comes from the per-category table."""
        for candidate in get_candidates(client):
            expected = main.LEAD_TIME_DAYS.get(candidate["category"], main.DEFAULT_LEAD_TIME_DAYS)
            assert candidate["lead_time_days"] == expected


class TestRestockOrders:
    """Test suite for submitting and listing restock orders."""

    def test_get_orders_initially_empty(self, client):
        """Test that no restock orders exist before any are placed."""
        response = client.get("/api/restocking/orders")
        assert response.status_code == 200
        assert response.json() == []

    def test_create_order(self, client):
        """Test placing a restock order computes totals and delivery server-side."""
        candidates = get_candidates(client)[:2]
        payload = {
            "budget": 1_000_000,
            "items": [{"sku": c["sku"], "quantity": c["recommended_qty"]} for c in candidates],
        }

        response = client.post("/api/restocking/orders", json=payload)
        assert response.status_code == 201

        order = response.json()
        assert order["status"] == "Submitted"
        assert order["order_number"].startswith("RST-")
        assert order["budget"] == 1_000_000
        assert len(order["items"]) == 2

        expected_total = sum(c["line_cost"] for c in candidates)
        assert abs(order["total_value"] - expected_total) < 0.01

        expected_lead = max(c["lead_time_days"] for c in candidates)
        assert order["lead_time_days"] == expected_lead

        order_date = datetime.fromisoformat(order["order_date"])
        expected_delivery = datetime.fromisoformat(order["expected_delivery"])
        assert expected_delivery - order_date == timedelta(days=expected_lead)

    def test_create_order_ignores_client_prices(self, client):
        """Test that unit prices come from server data, not the request."""
        candidate = get_candidates(client)[0]
        payload = {
            "budget": 1_000_000,
            "items": [{"sku": candidate["sku"], "quantity": 10, "unit_price": 0.01}],
        }
        response = client.post("/api/restocking/orders", json=payload)
        assert response.status_code == 201
        assert response.json()["items"][0]["unit_price"] == candidate["unit_cost"]

    def test_created_orders_listed_newest_first(self, client):
        """Test that submitted orders appear in the list, newest first."""
        sku = get_candidates(client)[0]["sku"]
        for _ in range(2):
            response = client.post("/api/restocking/orders",
                                   json={"budget": 1_000_000, "items": [{"sku": sku, "quantity": 1}]})
            assert response.status_code == 201

        data = client.get("/api/restocking/orders").json()
        assert [o["order_number"][-4:] for o in data] == ["0002", "0001"]

    def test_create_order_over_budget(self, client):
        """Test that an order whose total exceeds the budget is rejected."""
        candidate = get_candidates(client)[0]
        payload = {
            "budget": candidate["line_cost"] - 1,
            "items": [{"sku": candidate["sku"], "quantity": candidate["recommended_qty"]}],
        }
        response = client.post("/api/restocking/orders", json=payload)
        assert response.status_code == 400
        assert "exceeds budget" in response.json()["detail"]
        assert main.restock_orders == []

    def test_create_order_unknown_sku(self, client):
        """Test that an unknown SKU is rejected."""
        payload = {"budget": 1000, "items": [{"sku": "NOPE-999", "quantity": 1}]}
        response = client.post("/api/restocking/orders", json=payload)
        assert response.status_code == 400
        assert "unknown sku" in response.json()["detail"].lower()

    def test_create_order_duplicate_sku(self, client):
        """Test that the same SKU cannot appear twice in one order."""
        sku = get_candidates(client)[0]["sku"]
        payload = {"budget": 1_000_000, "items": [{"sku": sku, "quantity": 1}, {"sku": sku, "quantity": 2}]}
        response = client.post("/api/restocking/orders", json=payload)
        assert response.status_code == 400
        assert "duplicate" in response.json()["detail"].lower()

    def test_create_order_empty_items(self, client):
        """Test that an order with no items fails validation."""
        response = client.post("/api/restocking/orders", json={"budget": 1000, "items": []})
        assert response.status_code == 422

    def test_create_order_zero_quantity(self, client):
        """Test that non-positive quantities fail validation."""
        sku = get_candidates(client)[0]["sku"]
        response = client.post("/api/restocking/orders",
                               json={"budget": 1000, "items": [{"sku": sku, "quantity": 0}]})
        assert response.status_code == 422

    def test_create_order_non_positive_budget(self, client):
        """Test that a zero budget fails validation."""
        sku = get_candidates(client)[0]["sku"]
        response = client.post("/api/restocking/orders",
                               json={"budget": 0, "items": [{"sku": sku, "quantity": 1}]})
        assert response.status_code == 422
