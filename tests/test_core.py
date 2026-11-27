import unittest

from flat_associative_array_py import FlatAssociativeArray


class FlatAssociativeArrayTest(unittest.TestCase):
    def test_empty(self):
        a = FlatAssociativeArray()
        self.assertEqual(len(a), 0)
        self.assertEqual(a.keys(), [])
        self.assertEqual(a.values(), [])
        self.assertEqual(a.items(), [])
        self.assertNotIn("x", a)

    def test_set_and_get(self):
        a = FlatAssociativeArray()
        a["b"] = 2
        a["a"] = 1
        a["c"] = 3
        self.assertEqual(a["a"], 1)
        self.assertEqual(a["b"], 2)
        self.assertEqual(a["c"], 3)
        self.assertEqual(a.keys(), ["a", "b", "c"])
        self.assertEqual(a.values(), [1, 2, 3])

    def test_overwrite(self):
        a = FlatAssociativeArray([("k", 1)])
        a["k"] = 99
        self.assertEqual(a["k"], 99)
        self.assertEqual(len(a), 1)

    def test_missing_key_raises(self):
        a = FlatAssociativeArray()
        with self.assertRaises(KeyError):
            _ = a["missing"]

    def test_delete(self):
        a = FlatAssociativeArray([("a", 1), ("b", 2), ("c", 3)])
        del a["b"]
        self.assertEqual(a.keys(), ["a", "c"])
        self.assertEqual(a.values(), [1, 3])
        with self.assertRaises(KeyError):
            del a["b"]

    def test_contains(self):
        a = FlatAssociativeArray([("x", 1)])
        self.assertIn("x", a)
        self.assertNotIn("y", a)

    def test_iteration_sorted(self):
        a = FlatAssociativeArray([("c", 3), ("a", 1), ("b", 2)])
        self.assertEqual(list(a), ["a", "b", "c"])

    def test_get(self):
        a = FlatAssociativeArray([("a", 1)])
        self.assertEqual(a.get("a"), 1)
        self.assertIsNone(a.get("b"))
        self.assertEqual(a.get("b", 42), 42)

    def test_setdefault(self):
        a = FlatAssociativeArray()
        self.assertEqual(a.setdefault("a", 1), 1)
        self.assertEqual(a.setdefault("a", 2), 1)
        self.assertEqual(a["a"], 1)

    def test_pop(self):
        a = FlatAssociativeArray([("a", 1), ("b", 2)])
        self.assertEqual(a.pop("a"), 1)
        self.assertEqual(a.keys(), ["b"])
        self.assertEqual(a.pop("missing", 7), 7)
        with self.assertRaises(KeyError):
            a.pop("missing")

    def test_popitem(self):
        a = FlatAssociativeArray([("a", 1), ("b", 2)])
        self.assertEqual(a.popitem(), ("b", 2))
        self.assertEqual(a.popitem(), ("a", 1))
        with self.assertRaises(KeyError):
            a.popitem()

    def test_clear(self):
        a = FlatAssociativeArray([("a", 1)])
        a.clear()
        self.assertEqual(len(a), 0)

    def test_update(self):
        a = FlatAssociativeArray([("a", 1)])
        a.update([("b", 2), ("a", 3)])
        self.assertEqual(a.items(), [("a", 3), ("b", 2)])

    def test_equality(self):
        a = FlatAssociativeArray([("a", 1), ("b", 2)])
        b = FlatAssociativeArray([("b", 2), ("a", 1)])
        self.assertEqual(a, b)
        self.assertEqual(a, {"a": 1, "b": 2})
        self.assertNotEqual(a, {"a": 1})
        self.assertNotEqual(a, {"a": 1, "b": 3})
        self.assertNotEqual(a, 5)

    def test_repr(self):
        a = FlatAssociativeArray([("a", 1)])
        self.assertEqual(repr(a), "FlatAssociativeArray({'a': 1})")

    def test_unorderable_keys_raise(self):
        # Keys must be mutually comparable; mixing str and int should fail
        # when bisect tries to compare them.
        a = FlatAssociativeArray()
        a[1] = "one"
        with self.assertRaises(TypeError):
            a["two"] = 2


if __name__ == "__main__":
    unittest.main()
