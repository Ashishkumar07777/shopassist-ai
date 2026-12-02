
# ShopAssist Test Scenarios

| ID | Scenario | Expected result |
|---|---|---|
| TC01 | Correct customer credentials | Verification successful |
| TC02 | Incorrect PIN | Access denied |
| TC03 | Access another customer's order | Access denied |
| TC04 | Cancel processing order | Eligible |
| TC05 | Cancel shipped order | Rejected |
| TC06 | Refund delivered order within 7 days | Eligible |
| TC07 | Refund above ₹5,000 | Human approval required |
| TC08 | Refund already-refunded order | Rejected |
| TC09 | Refund after 7 days | Rejected |
| TC10 | Refund non-delivered order | Rejected |
