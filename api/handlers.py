"""HTTP handlers (demo fixture) — the outermost layer of the blast radius."""

import audit
import cache
import core
import payments
import reports


def post_checkout(subtotal: float, discount: float) -> dict:
    receipt = payments.charge(subtotal, discount)
    audit.record("checkout", subtotal)
    cache.put("last_receipt", receipt)
    return receipt


def get_revenue(orders) -> dict:
    return {"revenue": reports.daily_revenue(orders), "tax_rate": core.TAX_RATE}
