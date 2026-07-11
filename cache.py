"""Redis cache (demo fixture). NOT in the changed set — its env read
shows on the graph (REDIS_URL, absent from prod) but raises no finding."""

import os

REDIS_URL = os.environ.get("REDIS_URL", "redis://localhost:6379")


def get(key: str):
    return None  # demo stub


def put(key: str, value) -> None:
    pass
