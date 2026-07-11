"""Audit trail (demo fixture) — CHANGED this release.

Second deploy breaker: AUDIT_BUCKET is set on dev laptops but missing
from deploy/prod.env, so the audit writer crashes on first import in prod.
"""

import os

import core
import db

AUDIT_BUCKET = os.environ["AUDIT_BUCKET"]


def record(event: str, amount: float) -> dict:
    taxed = core.calculate_total(amount)
    db.connect()
    return {"bucket": AUDIT_BUCKET, "event": event, "amount": taxed}
