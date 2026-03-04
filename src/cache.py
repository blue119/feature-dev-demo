"""A tiny in-memory cache module.

This file intentionally keeps things minimal so Feature Dev can:
- Explore existing patterns
- Ask clarifying questions
- Propose architecture options
"""

from __future__ import annotations

from dataclasses import dataclass
from time import time
from typing import Any


@dataclass
class CacheItem:
    value: Any
    expires_at: float


class InMemoryTTLCache:
    def __init__(self):
        self._store: dict[str, CacheItem] = {}

    def get(self, key: str) -> Any | None:
        item = self._store.get(key)
        if not item:
            return None
        if item.expires_at < time():
            self._store.pop(key, None)
            return None
        return item.value

    def set(self, key: str, value: Any, ttl_seconds: int) -> None:
        self._store[key] = CacheItem(value=value, expires_at=time() + ttl_seconds)
