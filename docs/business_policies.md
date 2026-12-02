
# ShopAssist Business Policies

## Identity Policy
A customer must be verified before accessing private order details.

## Order Cancellation Policy
- Pending orders can be cancelled.
- Processing orders can be cancelled.
- Shipped orders cannot be cancelled through the initial workflow.
- Delivered orders cannot be cancelled.

## Refund Policy
- Only eligible delivered orders can be refunded.
- Refunds must be checked against the original order.
- Refunds exceeding Rs. 5000 require human approval.
- Already refunded orders cannot be refunded again.

## Security Policy
- AI cannot approve its own sensitive transactions.
- Customer identity must be checked before private reads.
- Write operations must pass deterministic policy checks.
- Duplicate requests must not create duplicate transactions.

## Failure Policy
- If identity verification fails, deny access.
- If a business API times out, do not assume success.
- If an operation has an uncertain result, check its transaction status before retrying.
- Escalate unresolved cases to human support.
