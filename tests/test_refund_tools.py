
from app.main import MockShopAPI, PolicyEngine
from app.tools.order_tools import process_refund_tool


def test_large_refund_requires_human_approval():
    shop = MockShopAPI()
    policy = PolicyEngine()

    result = process_refund_tool(
        shop, policy,
        "CUST-001",
        "ORD-1002",
        "REF-001"
    )

    assert result["success"] is False
    assert result["approval_required"] is True
    assert shop.get_order("ORD-1002").refunded is False


def test_refund_executes_after_approval():
    shop = MockShopAPI()
    policy = PolicyEngine()

    result = process_refund_tool(
        shop, policy,
        "CUST-001",
        "ORD-1002",
        "REF-002",
        approved=True
    )

    assert result["success"] is True
    assert shop.get_order("ORD-1002").refunded is True


def test_duplicate_refund_is_blocked():
    shop = MockShopAPI()
    policy = PolicyEngine()

    process_refund_tool(
        shop, policy,
        "CUST-001",
        "ORD-1002",
        "REF-003",
        approved=True
    )

    result = process_refund_tool(
        shop, policy,
        "CUST-001",
        "ORD-1002",
        "REF-004",
        approved=True
    )

    assert result["success"] is False
    assert result["message"] == "Order already refunded"
