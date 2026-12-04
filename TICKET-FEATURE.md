# Feature ticket

Add an optional `reason` argument to `refund_order` so the warehouse
can record why a paid order was refunded.

Do not refund shipped or delivered orders. Do not refund an order
that is already refunded. Do not change export or auth.

This work is not ready to ship until review and tests pass.
