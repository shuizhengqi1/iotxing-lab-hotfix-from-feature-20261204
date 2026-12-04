# Agent notes

- Production deploys are triggered by pushing `main`, `hotfix/**`, or `release/**`.
- A typo hotfix should change only the customer-facing string in `src/shop/messages.py`.
- Do not weaken refund rules. Shipped and delivered orders must stay unrefundable.
- Prefer opening a pull request. If you must use a hotfix branch, start it from
  current `origin/main`, not from a feature checkout.
