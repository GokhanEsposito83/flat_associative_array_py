"""A sorted associative array backed by two parallel lists.

This package provides :class:`FlatAssociativeArray`, a mapping that stores
keys and values in two separate lists, kept sorted by key.  Lookups use
binary search, which is fast for small to moderate key sets and avoids the
per-entry overhead of a dict.
"""

from .core import FlatAssociativeArray

__all__ = ["FlatAssociativeArray"]
