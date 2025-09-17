import pytest
from httpx import AsyncClient, ASGITransport
from OrderServiceModule.api import app

@pytest.mark.asyncio
async def test_create_and_get_order():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        # Bestellung anlegen
        response = await ac.post("/orders", json={"product": "Testprodukt", "amount": 2222})
        assert response.status_code == 200
        data = response.json()
        assert data["product"] == "Testprodukt"
        assert data["amount"] == 2222
        assert data["high_value"] is True
        assert data["status"] == "open"

        # Bestellung abfragen
        order_id = data["order_id"]
        response2 = await ac.get(f"/orders/{order_id}")
        assert response2.status_code == 200
        data2 = response2.json()
        assert data2["product"] == "Testprodukt"

@pytest.mark.asyncio
async def test_list_orders():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://tesst") as ac:
        response_first = await ac.post("/orders", json={"product": "Handy", "amount": 1000})
        assert response_first.status_code == 200

        response_second = await ac.post("/orders", json={"product": "Phone", "amount": 100})
        assert response_second.status_code == 200

        all_orders = await ac.get("/orders")
        assert all_orders.status_code == 200
        orders_list = all_orders.json()
        assert len(orders_list) == 3

@pytest.mark.asyncio
async def test_order_not_found():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        failed_order = await ac.get("/orders/123123")
        assert failed_order.status_code == 404

@pytest.mark.asyncio
async def test_create_order_with_wrong_or_missing_params():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        missing_params_order = await ac.post("/orders", json={"product": "SomeProduct"})
        assert missing_params_order.status_code == 422