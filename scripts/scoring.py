"""Demand score: a reproducible 1-10 number from public GitHub counts.

No model opinion is involved. Each input is log-scaled between a floor and a
ceiling, then weighted: reactions 60%, comments 20%, repository stars 20%.
"""
from __future__ import annotations

import math

# input -> (floor, ceiling, weight)
WEIGHTS: dict[str, tuple[int, int, float]] = {
    "reactions": (10, 1_000, 0.6),
    "comments": (1, 200, 0.2),
    "stars": (1_000, 200_000, 0.2),
}


def _log_fraction(value: int, floor: int, ceiling: int) -> float:
    clamped = min(max(value, floor), ceiling)
    return math.log(clamped / floor) / math.log(ceiling / floor)


def demand_score(reactions: int, comments: int, stars: int) -> int:
    values = {"reactions": reactions, "comments": comments, "stars": stars}
    total = sum(
        weight * _log_fraction(values[name], floor, ceiling)
        for name, (floor, ceiling, weight) in WEIGHTS.items()
    )
    return 1 + round(9 * total)
