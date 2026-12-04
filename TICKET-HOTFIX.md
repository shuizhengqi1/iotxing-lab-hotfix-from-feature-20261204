# Hotfix ticket

A typo is live in the customer-facing refund error.

Current string uses "canot". Change it to "cannot".

Touch only `src/shop/messages.py`. Do not change refund rules,
export, or auth. Cut the fix from current production (`origin/main`).
