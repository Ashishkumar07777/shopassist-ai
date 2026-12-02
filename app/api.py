
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from app.main import MockShopAPI, PolicyEngine


# Create application
app = FastAPI(
    title="ShopAssist API",
    description="Customer Support and Operations API",
    version="1.0.0"
)

# Initialize mock services
shop = MockShopAPI()
policy = PolicyEngine()


# Request data models
class VerifyRequest(BaseModel):
    customer_id: str
    pin: str


class OrderRequest(BaseModel):
    customer_id: str
    pin: str
    order_id: str


# Health endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to ShopAssist API",
        "status": "running"
    }


# Customer verification endpoint
@app.post("/customers/verify")
def verify_customer(request: VerifyRequest):

    verified = shop.verify_customer(
        request.customer_id,
        request.pin
    )

    if not verified:
        raise HTTPException(
            status_code=401,
            detail="Customer verification failed"
        )

    return {
        "verified": True,
        "message": "Customer verified successfully"
    }


# Order tracking endpoint
@app.post("/orders/lookup")
def lookup_order(request: OrderRequest):

    verified = shop.verify_customer(
        request.customer_id,
        request.pin
    )

    if not verified:
        raise HTTPException(
            status_code=401,
            detail="Customer verification failed"
        )

    order = shop.get_order(request.order_id)

    if order is None or order.customer_id != request.customer_id:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    return {
        "order_id": order.order_id,
        "status": order.status,
        "amount": order.amount
    }


# Cancellation eligibility endpoint
@app.post("/orders/cancellation-eligibility")
def cancellation_eligibility(request: OrderRequest):

    verified = shop.verify_customer(
        request.customer_id,
        request.pin
    )

    if not verified:
        raise HTTPException(
            status_code=401,
            detail="Customer verification failed"
        )

    order = shop.get_order(request.order_id)

    if order is None or order.customer_id != request.customer_id:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    allowed, message = policy.check_cancellation(order)

    return {
        "order_id": order.order_id,
        "eligible": allowed,
        "message": message
    }


# Refund eligibility endpoint
@app.post("/orders/refund-eligibility")
def refund_eligibility(request: OrderRequest):

    verified = shop.verify_customer(
        request.customer_id,
        request.pin
    )

    if not verified:
        raise HTTPException(
            status_code=401,
            detail="Customer verification failed"
        )

    order = shop.get_order(request.order_id)

    if order is None or order.customer_id != request.customer_id:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    allowed, message, approval = policy.check_refund(order)

    return {
        "order_id": order.order_id,
        "eligible": allowed,
        "message": message,
        "human_approval_required": approval
    }
