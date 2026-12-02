
from app.main import MockShopAPI
from app.tools.order_tools import (
    OrderLookupInput,
    get_order_tool
)


def test_customer_can_read_own_order():
    shop = MockShopAPI()

    request = OrderLookupInput(
        customer_id="CUST-001",
        order_id="ORD-1001"
    )

    result = get_order_tool(shop, request)

    assert result["success"] is True
    assert result["status"] == "shipped"


def test_customer_cannot_read_another_customers_order():
    shop = MockShopAPI()

    request = OrderLookupInput(
        customer_id="CUST-999",
        order_id="ORD-1001"
    )

    result = get_order_tool(shop, request)

    assert result["success"] is False
    assert result["message"] == "Access denied"
