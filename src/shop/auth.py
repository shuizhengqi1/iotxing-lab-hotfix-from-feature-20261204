"""Tiny auth helper. Export and refund callers must pass a user."""


def is_staff(user: dict | None) -> bool:
    return bool(user) and user.get("role") in {"staff", "admin"}
