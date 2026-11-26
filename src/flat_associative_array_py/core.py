"""Core implementation of the flat associative array."""

from bisect import bisect_left, insort
from typing import Any, Iterable, Iterator, List, Optional, Tuple


class FlatAssociativeArray:
    """A sorted associative array backed by two parallel lists.

    Keys are kept in a sorted list and values live in a parallel list at the
    same index.  Lookups are performed with :func:`bisect.bisect_left`, which
    is O(log n) comparisons but O(n) for insertion and deletion because the
    underlying lists must shift elements.  This trade-off is deliberate: for
    small key sets the memory saved by avoiding a hash table per entry
    outweighs the cost of shifting, and the sorted order makes range queries
    and deterministic iteration trivial.

    Keys must be mutually comparable (they are sorted with ``<``).  Values
    may be any object.
    """

    __slots__ = ("_keys", "_values")

    def __init__(self, items: Optional[Iterable[Tuple[Any, Any]]] = None) -> None:
        """Create an array, optionally populated from ``items``.

        If ``items`` contains duplicate keys, the last value for a given key
        wins, matching the behaviour of ``dict``.
        """
        self._keys: List[Any] = []
        self._values: List[Any] = []
        if items is not None:
            for key, value in items:
                self[key] = value

    def __len__(self) -> int:
        return len(self._keys)

    def __contains__(self, key: Any) -> bool:
        return self._index(key) is not None

    def __iter__(self) -> Iterator[Any]:
        """Iterate over keys in sorted order."""
        return iter(self._keys)

    def __getitem__(self, key: Any) -> Any:
        idx = self._index(key)
        if idx is None:
            raise KeyError(key)
        return self._values[idx]

    def __setitem__(self, key: Any, value: Any) -> None:
        idx = bisect_left(self._keys, key)
        if idx < len(self._keys) and self._keys[idx] == key:
            self._values[idx] = value
        else:
            self._keys.insert(idx, key)
            self._values.insert(idx, value)

    def __delitem__(self, key: Any) -> None:
        idx = self._index(key)
        if idx is None:
            raise KeyError(key)
        del self._keys[idx]
        del self._values[idx]

    def __eq__(self, other: object) -> bool:
        """Two arrays are equal if they have the same key-value pairs.

        Comparison is order-insensitive: the arrays are sorted by key, so
        equality reduces to comparing the parallel lists.  Comparing against
        a plain ``dict`` is also supported because that is the natural
        interchange type.
        """
        if isinstance(other, FlatAssociativeArray):
            return self._keys == other._keys and self._values == other._values
        if isinstance(other, dict):
            if len(self) != len(other):
                return False
            for key, value in zip(self._keys, self._values):
                if key not in other or other[key] != value:
                    return False
            return True
        return NotImplemented

    def __repr__(self) -> str:
        pairs = ", ".join(f"{k!r}: {v!r}" for k, v in zip(self._keys, self._values))
        return f"{type(self).__name__}({{{pairs}}})"

    def _index(self, key: Any) -> Optional[int]:
        """Return the index of ``key``, or ``None`` if absent.

        ``bisect_left`` gives the insertion point; we must check the key at
        that position to distinguish a hit from a miss.
        """
        idx = bisect_left(self._keys, key)
        if idx < len(self._keys) and self._keys[idx] == key:
            return idx
        return None

    def get(self, key: Any, default: Any = None) -> Any:
        """Return the value for ``key``, or ``default`` if absent."""
        idx = self._index(key)
        if idx is None:
            return default
        return self._values[idx]

    def keys(self) -> List[Any]:
        """Return a list of keys in sorted order."""
        return list(self._keys)

    def values(self) -> List[Any]:
        """Return a list of values in key order."""
        return list(self._values)

    def items(self) -> List[Tuple[Any, Any]]:
        """Return a list of ``(key, value)`` pairs in key order."""
        return list(zip(self._keys, self._values))

    def setdefault(self, key: Any, default: Any = None) -> Any:
        """Return the value for ``key``, inserting ``default`` if absent."""
        idx = self._index(key)
        if idx is not None:
            return self._values[idx]
        self[key] = default
        return default

    def pop(self, key: Any, *args: Any) -> Any:
        """Remove ``key`` and return its value.

        If ``key`` is missing and a default was supplied, return that default.
        Otherwise raise :exc:`KeyError`.
        """
        if len(args) > 1:
            raise TypeError(f"pop expected at most 2 arguments, got {1 + len(args)}")
        idx = self._index(key)
        if idx is None:
            if args:
                return args[0]
            raise KeyError(key)
        value = self._values[idx]
        del self._keys[idx]
        del self._values[idx]
        return value

    def popitem(self) -> Tuple[Any, Any]:
        """Remove and return the last ``(key, value)`` pair in sort order."""
        if not self._keys:
            raise KeyError("popitem(): array is empty")
        key = self._keys.pop()
        value = self._values.pop()
        return key, value

    def clear(self) -> None:
        """Remove all entries."""
        self._keys.clear()
        self._values.clear()

    def update(self, other: Iterable[Tuple[Any, Any]]) -> None:
        """Add or overwrite entries from ``other``."""
        for key, value in other:
            self[key] = value
