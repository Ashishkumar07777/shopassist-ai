
from pydantic import BaseModel, Field


# 1. Define input structure
class OrderLookupInput(BaseModel):
    customer_id: str = Field(min_length=1)
    order_id: str = Field(min_length=1)


# 2. Create the read tool
def get_order_tool(shop, request: OrderLookupInput):

    order = shop.get_order(request.order_id)

    if order is None:
        return {
            "success": False,
            "message": "Order not found"
        }

    if order.customer_id != request.customer_id:
        return {
            "success": False,
            "message": "Access denied"
        }

    return {
        "success": True,
        "order_id": order.order_id,
        "status": order.status,
        "amount": order.amount
    }

def cancel_order_tool(shop, policy, customer_id, order_id):

    # 1. Verify order exists
    order = shop.get_order(order_id)

    if order is None:
        return {"success": False, "message": "Order not found"}

    # 2. Verify ownership
    if order.customer_id != customer_id:
        return {"success": False, "message": "Access denied"}

    # 3. Check business policy
    allowed, message = policy.check_cancellation(order)

    if not allowed:
        return {"success": False, "message": message}

    # 4. Execute authorized operation
    success, result = shop.cancel_order(order_id)

    return {
        "success": success,
        "message": result,
        "order_id": order_id
    }

def process_refund_tool(
    shop,
    policy,
    customer_id,
    order_id,
    operation_id,
    approved=False
):
    order = shop.get_order(order_id)

    if order is None:
        return {"success": False, "message": "Order not found"}

    if order.customer_id != customer_id:
        return {"success": False, "message": "Access denied"}

    # Check whether this exact operation was already processed
    if order.refund_operation_id == operation_id:
        return {
            "success": True,
            "message": "This refund operation was already processed",
            "duplicate": True
        }

    allowed, message, approval_required = policy.check_refund(order)

    if not allowed:
        return {"success": False, "message": message}

    if approval_required and not approved:
        return {
            "success": False,
            "message": "Human approval required",
            "approval_required": True
        }

    success, result = shop.process_refund(order_id, operation_id)

    return {
        "success": success,
        "message": result,
        "order_id": order_id,
        "duplicate": False
    }
