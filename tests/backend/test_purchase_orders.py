"""
Tests for purchase order API endpoints.
"""
import pytest

import main


@pytest.fixture(autouse=True)
def reset_purchase_orders():
    """Purchase orders are module-level state; restore the loaded data after each test."""
    original = list(main.purchase_orders)
    original_counter = main.purchase_order_counter
    yield
    main.purchase_orders[:] = original
    main.purchase_order_counter = original_counter


@pytest.fixture
def backlog_item_id(client):
    """A backlog item that has no purchase order yet."""
    backlog = client.get("/api/backlog").json()
    item = next(item for item in backlog if not item["has_purchase_order"])
    return item["id"]


def make_po(client, backlog_item_id, **overrides):
    """Create a purchase order through the API and return the response."""
    payload = {
        "backlog_item_id": backlog_item_id,
        "supplier_name": "Acme Components",
        "quantity": 350,
        "unit_cost": 12.5,
        "expected_delivery_date": "2025-10-20",
        "notes": "Expedite",
    }
    payload.update(overrides)
    return client.post("/api/purchase-orders", json=payload)


class TestPurchaseOrderEndpoints:
    """Test suite for purchase order endpoints."""

    def test_create_purchase_order(self, client, backlog_item_id):
        """Test creating a purchase order returns 201 with generated fields."""
        response = make_po(client, backlog_item_id)
        assert response.status_code == 201

        po = response.json()
        assert po["backlog_item_id"] == backlog_item_id
        assert po["supplier_name"] == "Acme Components"
        assert po["quantity"] == 350
        assert po["unit_cost"] == 12.5
        assert po["expected_delivery_date"] == "2025-10-20"
        assert po["notes"] == "Expedite"
        assert po["id"].startswith("PO-")
        assert po["status"] == "Pending"
        assert "T" in po["created_date"]

    def test_create_purchase_order_without_notes(self, client, backlog_item_id):
        """Test that notes are optional."""
        payload = {
            "backlog_item_id": backlog_item_id,
            "supplier_name": "Acme Components",
            "quantity": 1,
            "unit_cost": 0,
            "expected_delivery_date": "2025-10-20T09:00:00",
        }
        response = client.post("/api/purchase-orders", json=payload)
        assert response.status_code == 201
        assert response.json()["notes"] is None

    def test_purchase_order_ids_unique(self, client):
        """Test that each purchase order gets its own id."""
        backlog = client.get("/api/backlog").json()
        free = [item["id"] for item in backlog if not item["has_purchase_order"]][:2]
        assert len(free) == 2

        ids = {make_po(client, item_id).json()["id"] for item_id in free}
        assert len(ids) == 2

    def test_get_purchase_order_by_backlog_item(self, client, backlog_item_id):
        """Test fetching the purchase order for a backlog item."""
        created = make_po(client, backlog_item_id).json()

        response = client.get(f"/api/purchase-orders/{backlog_item_id}")
        assert response.status_code == 200
        assert response.json() == created

    def test_get_purchase_order_none_exists(self, client, backlog_item_id):
        """Test fetching a purchase order for a backlog item without one."""
        response = client.get(f"/api/purchase-orders/{backlog_item_id}")
        assert response.status_code == 404
        assert "not found" in response.json()["detail"].lower()

    def test_backlog_flag_after_create(self, client, backlog_item_id):
        """Test that GET /api/backlog reports the new purchase order."""
        make_po(client, backlog_item_id)

        backlog = client.get("/api/backlog").json()
        flags = {item["id"]: item["has_purchase_order"] for item in backlog}
        assert flags[backlog_item_id] is True
        # Only the targeted item changes
        assert sum(flags.values()) == len(main.purchase_orders)

    def test_create_purchase_order_unknown_backlog_item(self, client):
        """Test that the backlog item must exist."""
        response = make_po(client, "nonexistent-999")
        assert response.status_code == 404
        assert "not found" in response.json()["detail"].lower()

    def test_create_duplicate_purchase_order(self, client, backlog_item_id):
        """Test that a backlog item can only have one purchase order."""
        assert make_po(client, backlog_item_id).status_code == 201

        response = make_po(client, backlog_item_id, supplier_name="Other Supplier")
        assert response.status_code == 409
        assert "already has" in response.json()["detail"].lower()

        matching = [po for po in main.purchase_orders if po["backlog_item_id"] == backlog_item_id]
        assert len(matching) == 1

    @pytest.mark.parametrize("quantity", [0, -5])
    def test_create_purchase_order_invalid_quantity(self, client, backlog_item_id, quantity):
        """Test that quantity must be greater than zero."""
        response = make_po(client, backlog_item_id, quantity=quantity)
        assert response.status_code == 422

    def test_create_purchase_order_negative_unit_cost(self, client, backlog_item_id):
        """Test that unit cost can't be negative."""
        response = make_po(client, backlog_item_id, unit_cost=-0.01)
        assert response.status_code == 422

    @pytest.mark.parametrize("supplier_name", ["", "   "])
    def test_create_purchase_order_blank_supplier(self, client, backlog_item_id, supplier_name):
        """Test that a supplier name is required."""
        response = make_po(client, backlog_item_id, supplier_name=supplier_name)
        assert response.status_code == 422

    def test_create_purchase_order_invalid_date(self, client, backlog_item_id):
        """Test that the expected delivery date must be ISO 8601."""
        response = make_po(client, backlog_item_id, expected_delivery_date="10/20/2025")
        assert response.status_code == 422

    def test_failed_create_leaves_backlog_unchanged(self, client, backlog_item_id):
        """Test that a rejected request doesn't mark the backlog item."""
        make_po(client, backlog_item_id, quantity=0)

        backlog = client.get("/api/backlog").json()
        item = next(item for item in backlog if item["id"] == backlog_item_id)
        assert item["has_purchase_order"] is False
