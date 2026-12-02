
from app.main import MockShopAPI, PolicyEngine
from app.tools.order_tools import cancel_order_tool


def test_processing_order_can_be_cancelled():
    shop = MockShopAPI()
    policy = PolicyEngine()

    result = cancel_order_tool(
        shop,
        policy,
        "CUST-001",
        "ORD-1003"
    )

    assert result["success"] is True
    assert shop.get_order("ORD-1003").status == "cancelled"


def test_shipped_order_cannot_be_cancelled():
    shop = MockShopAPI()
    policy = PolicyEngine()

    result = cancel_order_tool(
        shop,
        policy,
        "CUST-001",
        "ORD-1001"
    )

    assert result["success"] is False
    assert shop.get_order("ORD-1001").status == "shipped"


def test_another_customer_cannot_cancel_order():
    shop = MockShopAPI()
    policy = PolicyEngine()

    result = cancel_order_tool(
        shop,
        policy,
        "CUST-999",
        "ORD-1003"
    )

    assert result["success"] is False
    assert shop.get_order("ORD-1003").status == "processing"
