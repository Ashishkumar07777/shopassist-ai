
from app.main import MockShopAPI, PolicyEngine


def test_processing_order_can_be_cancelled():
    shop = MockShopAPI()
    order = shop.get_order("ORD-1003")

    allowed, message = PolicyEngine.check_cancellation(order)

    assert allowed is True
    assert message == "Cancellation is eligible"


def test_shipped_order_cannot_be_cancelled():
    shop = MockShopAPI()
    order = shop.get_order("ORD-1001")

    allowed, message = PolicyEngine.check_cancellation(order)

    assert allowed is False


def test_delivered_order_is_eligible_for_refund():
    shop = MockShopAPI()
    order = shop.get_order("ORD-1002")

    allowed, message, approval = PolicyEngine.check_refund(order)

    assert allowed is True
    assert approval is True


def test_nonexistent_order_cannot_be_refunded():
    allowed, message, approval = PolicyEngine.check_refund(None)

    assert allowed is False
    assert approval is False
