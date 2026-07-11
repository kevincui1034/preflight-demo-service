"""Business metrics (demo fixture)."""

import core


def average_order(orders: list[tuple[float, float]]) -> float:
    if not orders:
        return 0.0
    return round(sum(core.calculate_total(s, d) for s, d in orders) / len(orders), 2)
