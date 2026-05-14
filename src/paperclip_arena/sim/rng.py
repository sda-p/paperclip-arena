"""Seeded randomness wrapper."""

from __future__ import annotations

import random
from dataclasses import dataclass, field


@dataclass
class SeededRng:
    """Small wrapper to keep random behavior explicit and injectable."""

    seed: int
    _random: random.Random = field(init=False, repr=False)

    def __post_init__(self) -> None:
        self._random = random.Random(self.seed)

    def randint(self, low: int, high: int) -> int:
        return self._random.randint(low, high)

    def chance(self, probability: float) -> bool:
        if probability < 0 or probability > 1:
            raise ValueError("probability must be between 0 and 1")
        return self._random.random() < probability
