# flat_associative_array_py

A sorted associative array backed by two parallel lists, using binary search for lookups to minimize memory overhead for small key sets.

```python
from flat_associative_array_py import FlatAssociativeArray

a = FlatAssociativeArray([("b", 2), ("a", 1)])
a["c"] = 3
print(a["a"])          # 1
print(a.keys())         # ['a', 'b', 'c']
print(a.items())        # [('a', 1), ('b', 2), ('c', 3)]
print(a.get("z", 0))    # 0
```

## Why this exists

Python's `dict` is excellent, but each entry carries the overhead of a hash table slot. For very small key sets — configuration lookups, fixed vocabularies, test fixtures — that overhead can dominate. This library stores keys in one sorted list and values in a parallel list at the same index. Lookups use `bisect.bisect_left`, so they are O(log n) comparisons, and iteration is deterministic and sorted. The trade-off is that insertion and deletion are O(n) because the underlying lists must shift; that is acceptable when the array is small or read-mostly.

## Edge cases

Keys must be mutually comparable: they are sorted with `<`. Mixing types that cannot be ordered (for example `int` and `str`) raises `TypeError` at insertion time, which is the same behaviour you get from `sorted()` on such a list. Duplicate keys in the constructor follow `dict` semantics — the last value wins.
