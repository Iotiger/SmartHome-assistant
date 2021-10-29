from __future__ import annotations

from collections import defaultdict
from typing import Dict


class InMemoryMetrics:
    def __init__(self) -> None:
        self.counters: Dict[str, int] = defaultdict(int)

    def inc(self, key: str, value: int = 1) -> None:
        self.counters[key] += value

    def snapshot(self) -> Dict[str, int]:
        return dict(self.counters)


metrics = InMemoryMetrics()



# tweak 7 at 2025-09-25 10:24:26

# tweak 24 at 2025-09-25 10:24:35

# tweak 7 at 2025-09-25 10:40:52

