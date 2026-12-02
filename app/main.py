
from enum import Enum
from dataclasses import dataclass


# 1. Define conversation states
class SupportState(Enum):
    NEW = "new"
    IDENTITY_CHECK = "identity_check"
    VERIFIED = "verified"
    POLICY_CHECK = "policy_check"
    AWAITING_APPROVAL = "awaiting_approval"
    RESOLVED = "resolved"
    DENIED = "denied"
    ESCALATED = "escalated"


# 2. Define customer data
@dataclass
class Customer:
    customer_id: str
    name: str
    pin: str


# 3. Define order data
@dataclass
class Order:
    order_id: str
    customer_id: str
    status: str
    amount: float
    delivered_days_ago: int = 0
    refunded: bool = False
    refund_operation_id: str | None = None


# 4. Mock business API

class MockShopAPI:

    def __init__(self):
        self.customers = {
            "CUST-001": Customer(
                "CUST-001", "Rahul", "1234"
            )
        }

        self.orders = {
            "ORD-1001": Order(
                "ORD-1001", "CUST-001", "shipped", 3200
            ),
            "ORD-1002": Order(
                "ORD-1002", "CUST-001", "delivered", 8000,
                delivered_days_ago=2
            ),
            "ORD-1003": Order(
                "ORD-1003", "CUST-001", "processing", 2500
            )
        }

    def verify_customer(self, customer_id, pin):
        customer = self.customers.get(customer_id)
        return customer is not None and customer.pin == pin

    def get_order(self, order_id):
        return self.orders.get(order_id)

    def cancel_order(self, order_id):
        order = self.get_order(order_id)

        if order is None:
            return False, "Order not found"

        # Low-level safety check
        if order.status not in ["pending", "processing"]:
            return False, "Order cannot be cancelled"

        order.status = "cancelled"

        return True, "Order cancelled successfully"

    def process_refund(self, order_id, operation_id):
        order = self.get_order(order_id)

        if order is None:
            return False, "Order not found"

        if order.refunded:
            return False, "Order already refunded"

        order.refunded = True
        order.refund_operation_id = operation_id

        return True, "Refund processed successfully"

    def verify_customer(self, customer_id, pin):
        customer = self.customers.get(customer_id)

        return customer is not None and customer.pin == pin

    def get_order(self, order_id):
        return self.orders.get(order_id)


# 5. Deterministic policy engine
class PolicyEngine:

    @staticmethod
    def check_cancellation(order):

        if order is None:
            return False, "Order not found"

        if order.status not in ["pending", "processing"]:
            return False, "Order cannot be cancelled"

        return True, "Cancellation is eligible"

    @staticmethod
    def check_refund(order):

        if order is None:
            return False, "Order not found", False

        if order.refunded:
            return False, "Order already refunded", False

        if order.status != "delivered":
            return False, "Only delivered orders are eligible", False

        if order.delivered_days_ago > 7:
            return False, "Refund period expired", False

        approval_required = order.amount > 5000

        return (
            True,
            "Refund is eligible",
            approval_required
        )


# 6. Scripted support workflow
def run_demo():

    api = MockShopAPI()
    policy = PolicyEngine()

    state = SupportState.NEW

    print("\n=== SHOPASSIST SUPPORT SYSTEM ===")

    state = SupportState.IDENTITY_CHECK

    customer_id = input("Customer ID: ")
    pin = input("Customer PIN: ")

    if not api.verify_customer(customer_id, pin):
        state = SupportState.DENIED
        print("Access denied: Identity verification failed")
        print("Final state:", state.value)
        return

    state = SupportState.VERIFIED
    print("\nCustomer verified successfully!")

    order_id = input("Enter order ID: ")

    # Verify that the order belongs to this customer
    order = api.get_order(order_id)

    if order is None or order.customer_id != customer_id:
        state = SupportState.DENIED
        print("Order not found or access denied")
        return

    print("\nOrder status:", order.status)
    print("Order amount: Rs.", order.amount)

    print("\nChoose an operation:")
    print("1. Track order")
    print("2. Cancel order")
    print("3. Request refund")

    choice = input("Your choice: ")

    state = SupportState.POLICY_CHECK

    if choice == "1":
        print("\nOrder tracking successful.")
        state = SupportState.RESOLVED

    elif choice == "2":
        allowed, message = policy.check_cancellation(order)

        print("\nPolicy result:", message)

        if allowed:
            print("Eligible for cancellation.")
            print("Actual cancellation is not implemented yet.")
            state = SupportState.RESOLVED
        else:
            state = SupportState.DENIED

    elif choice == "3":
        allowed, message, approval = policy.check_refund(order)

        print("\nPolicy result:", message)

        if not allowed:
            state = SupportState.DENIED

        elif approval:
            state = SupportState.AWAITING_APPROVAL
            print("Human approval required.")

        else:
            print("Eligible for refund.")
            print("Refund execution is not implemented yet.")
            state = SupportState.RESOLVED

    else:
        state = SupportState.ESCALATED
        print("Invalid request. Escalate to support.")

    print("\nFinal conversation state:", state.value)


if __name__ == "__main__":
    run_demo()
