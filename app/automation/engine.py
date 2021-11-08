from __future__ import annotations

from typing import Callable, Awaitable, Dict, Any, List
import asyncio


class AutomationRule:
    def __init__(
        self,
        rule_id: str,
        trigger: Callable[[], Awaitable[bool]],
        conditions: List[Callable[[], Awaitable[bool]]],
        actions: List[Callable[[], Awaitable[None]]],
    ) -> None:
        self.rule_id = rule_id
        self.trigger = trigger
        self.conditions = conditions
        self.actions = actions

    async def evaluate_and_run(self) -> bool:
        if not await self.trigger():
            return False
        for cond in self.conditions:
            if not await cond():
                return False
        for act in self.actions:
            await act()
        return True


class AutomationEngine:
    def __init__(self) -> None:
        self._rules: Dict[str, AutomationRule] = {}
        self._running = False

    def add_rule(self, rule: AutomationRule) -> None:
        self._rules[rule.rule_id] = rule

    def remove_rule(self, rule_id: str) -> None:
        self._rules.pop(rule_id, None)

    async def run_forever(self, interval_seconds: float = 1.0) -> None:
        self._running = True
        while self._running:
            await asyncio.gather(*(rule.evaluate_and_run() for rule in self._rules.values()))
            await asyncio.sleep(interval_seconds)

    def stop(self) -> None:
        self._running = False


engine = AutomationEngine()



# tweak 11 at 2025-09-25 10:24:28

# tweak 11 at 2025-09-25 10:40:54

