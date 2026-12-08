"""
Tests for restocking API endpoints (recommendations and restock orders).
"""
import pytest

import main


@pytest.fixture(autouse=True)
def reset_restock_orders():
    """Restock orders are module-level state; isolate each test from the others."""
    main.restock_orders.clear()
    yield
    main.restock_orders.clear()


def _shortfall_cost(client):
    data = client.get("/api/restocking/recommendations?budget=0").json()
    return data["total_shortfall_cost"]


class TestDemandForecastRestockFields:
    """The demand forecast carries the fields restocking depends on."""

    def test_demand_forecast_restock_field_types(self, client):
        """Test that every forecast has stock, cost and lead time."""
        data = client.get("/api/demand").json()
        assert len(data) > 0
        for f in data:
            assert isinstance(f["current_stock"], int)
            assert isinstance(f["unit_cost"], (int, float))
            assert isinstance(f["lead_time_days"], int)
            assert f["current_stock"] >= 0
            assert f["unit_cost"] > 0
            assert f["lead_time_days"] > 0


class TestRestockRecommendationEndpoints:
    """Test suite for GET /api/restocking/recommendations."""

    def test_get_recommendations_structure(self, client):
        """Test the response structure for a typical budget."""
        response = client.get("/api/restocking/recommendations?budget=5000")
        assert response.status_code == 200

        data = response.json()
        for key in ["budget", "total_cost", "remaining_budget", "total_shortfall_cost", "recommendations"]:
            assert key in data
        assert isinstance(data["recommendations"], list)
        assert len(data["recommendations"]) > 0

        rec = data["recommendations"][0]
        for key in ["item_sku", "item_name", "trend", "current_stock", "forecasted_demand",
                    "shortfall", "recommended_quantity", "unit_cost", "line_cost", "lead_time_days"]:
            assert key in rec

    def test_recommendations_stay_within_budget(self, client):
        """Test that the recommended total never exceeds the budget."""
        for budget in [0, 50, 1000, 3500, 7777.77, 12000]:
            data = client.get(f"/api/restocking/recommendations?budget={budget}").json()
            assert data["total_cost"] <= budget + 0.01
            assert abs(data["total_cost"] + data["remaining_budget"] - budget) < 0.01

    def test_recommendations_line_cost_calculation(self, client):
        """Test that line and total costs add up."""
        data = client.get("/api/restocking/recommendations?budget=8000").json()
        for rec in data["recommendations"]:
            assert abs(rec["line_cost"] - rec["recommended_quantity"] * rec["unit_cost"]) < 0.01
            assert 0 < rec["recommended_quantity"] <= rec["shortfall"]
        assert abs(sum(r["line_cost"] for r in data["recommendations"]) - data["total_cost"]) < 0.01

    def test_recommendations_only_items_with_shortfall(self, client):
        """Test that items with stock covering forecast demand are never recommended."""
        forecasts = client.get("/api/demand").json()
        covered = {f["item_sku"] for f in forecasts if f["forecasted_demand"] <= f["current_stock"]}
        data = client.get("/api/restocking/recommendations?budget=1000000").json()
        recommended = {r["item_sku"] for r in data["recommendations"]}
        assert recommended.isdisjoint(covered)

    def test_recommendations_full_budget_covers_all_shortfalls(self, client):
        """Test that a budget equal to the total shortfall cost fills every shortfall."""
        total = _shortfall_cost(client)
        data = client.get(f"/api/restocking/recommendations?budget={total}").json()
        for rec in data["recommendations"]:
            assert rec["recommended_quantity"] == rec["shortfall"]
        assert abs(data["total_cost"] - total) < 0.01

    def test_recommendations_prioritize_increasing_trend(self, client):
        """Test that increasing-trend items come before others in the ranking."""
        data = client.get("/api/restocking/recommendations?budget=1000000").json()
        trends = [r["trend"].lower() for r in data["recommendations"]]
        first_non_increasing = next((i for i, t in enumerate(trends) if t != "increasing"), len(trends))
        assert all(t != "increasing" for t in trends[first_non_increasing:])

    def test_recommendations_zero_budget(self, client):
        """Test that a zero budget recommends nothing."""
        data = client.get("/api/restocking/recommendations?budget=0").json()
        assert data["recommendations"] == []
        assert data["total_cost"] == 0

    def test_recommendations_negative_budget(self, client):
        """Test that a negative budget is rejected."""
        response = client.get("/api/restocking/recommendations?budget=-1")
        assert response.status_code == 422

    def test_recommendations_missing_budget(self, client):
        """Test that the budget parameter is required."""
        response = client.get("/api/restocking/recommendations")
        assert response.status_code == 422


class TestRestockOrderEndpoints:
    """Test suite for /api/restock-orders."""

    def test_get_restock_orders_empty(self, client):
        """Test that there are no restock orders before any are submitted."""
        response = client.get("/api/restock-orders")
        assert response.status_code == 200
        assert response.json() == []

    def test_create_restock_order(self, client):
        """Test submitting a restock order from recommendations."""
        recs = client.get("/api/restocking/recommendations?budget=5000").json()
        items = [{"item_sku": r["item_sku"], "quantity": r["recommended_quantity"]}
                 for r in recs["recommendations"]]

        response = client.post("/api/restock-orders", json={"items": items, "budget": 5000})
        assert response.status_code == 201

        order = response.json()
        assert order["status"] == "Submitted"
        assert order["order_number"].startswith("RST-")
        assert len(order["items"]) == len(items)
        assert abs(order["total_cost"] - recs["total_cost"]) < 0.01
        assert "T" in order["order_date"]
        assert "T" in order["expected_delivery"]

    def test_restock_order_lead_time_calculation(self, client):
        """Test that order lead time is the slowest item's lead time."""
        forecasts = {f["item_sku"]: f for f in client.get("/api/demand").json()}
        skus = ["WDG-001", "CTL-330", "GSK-203"]
        response = client.post("/api/restock-orders",
                               json={"items": [{"item_sku": s, "quantity": 1} for s in skus]})
        order = response.json()
        assert order["lead_time_days"] == max(forecasts[s]["lead_time_days"] for s in skus)

    def test_restock_order_uses_server_prices(self, client):
        """Test that line costs come from forecast data, not the client."""
        forecasts = {f["item_sku"]: f for f in client.get("/api/demand").json()}
        order = client.post("/api/restock-orders",
                            json={"items": [{"item_sku": "WDG-001", "quantity": 10, "unit_cost": 0.01}]}).json()
        line = order["items"][0]
        assert line["unit_cost"] == forecasts["WDG-001"]["unit_cost"]
        assert abs(line["line_cost"] - 10 * forecasts["WDG-001"]["unit_cost"]) < 0.01

    def test_submitted_order_appears_in_list(self, client):
        """Test that submitted orders are listed newest first."""
        first = client.post("/api/restock-orders", json={"items": [{"item_sku": "WDG-001", "quantity": 5}]}).json()
        second = client.post("/api/restock-orders", json={"items": [{"item_sku": "GSK-203", "quantity": 5}]}).json()

        data = client.get("/api/restock-orders").json()
        assert [o["id"] for o in data] == [second["id"], first["id"]]

    def test_restock_order_does_not_change_orders(self, client):
        """Test that restock orders are kept apart from customer orders."""
        before = len(client.get("/api/orders").json())
        client.post("/api/restock-orders", json={"items": [{"item_sku": "WDG-001", "quantity": 5}]})
        assert len(client.get("/api/orders").json()) == before

    def test_create_restock_order_unknown_sku(self, client):
        """Test that an unknown SKU returns 404."""
        response = client.post("/api/restock-orders", json={"items": [{"item_sku": "NOPE-999", "quantity": 1}]})
        assert response.status_code == 404
        assert "not found" in response.json()["detail"].lower()

    def test_create_restock_order_over_budget(self, client):
        """Test that an order costing more than its budget is rejected."""
        response = client.post("/api/restock-orders",
                               json={"items": [{"item_sku": "CTL-330", "quantity": 10}], "budget": 100})
        assert response.status_code == 400

    def test_create_restock_order_duplicate_sku(self, client):
        """Test that the same SKU twice in one order is rejected."""
        response = client.post("/api/restock-orders", json={"items": [
            {"item_sku": "WDG-001", "quantity": 1}, {"item_sku": "WDG-001", "quantity": 2}]})
        assert response.status_code == 400

    @pytest.mark.parametrize("payload", [
        {"items": []},
        {"items": [{"item_sku": "WDG-001", "quantity": 0}]},
        {"items": [{"item_sku": "WDG-001", "quantity": -3}]},
        {},
    ])
    def test_create_restock_order_invalid_payload(self, client, payload):
        """Test that empty orders and non-positive quantities are rejected."""
        response = client.post("/api/restock-orders", json=payload)
        assert response.status_code == 422
