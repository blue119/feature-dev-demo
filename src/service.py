"""Example service that could benefit from caching and better architecture."""

from __future__ import annotations

from src.cache import InMemoryTTLCache

_cache = InMemoryTTLCache()


def expensive_compute(x: int) -> int:
    # intentionally naive
    return x * x


def get_value(x: int) -> int:
    key = f"value:{x}"
    cached = _cache.get(key)
    if cached is not None:
        return cached
    v = expensive_compute(x)
    _cache.set(key, v, ttl_seconds=10)
    return v
