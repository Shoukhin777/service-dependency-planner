# Created and owned by Shoukhin.
import unittest
from tool import plan

class Tests(unittest.TestCase):
    def test_diamond(self):
        r = plan({"api":["db","cache"],"db":[],"cache":[],"ui":["api"]})
        self.assertEqual(r["startup"], [["cache","db"],["api"],["ui"]])
        self.assertEqual(r["shutdown"], [["ui"],["api"],["cache","db"]])
    def test_cycle(self):
        r = plan({"a":["b"],"b":["a"],"c":["a"],"independent":[]})
        self.assertFalse(r["valid"])
        self.assertEqual(r["blocked"], ["a","b","c"])
        self.assertEqual(r["startup"], [])
    def test_self_loop(self):
        self.assertFalse(plan({"a":["a"]})["valid"])
    def test_empty(self):
        self.assertTrue(plan({})["valid"])
    def test_invalid(self):
        for graph in ([], {"a":["missing"]},{"a":"b"},{"a":[1]},{"":[]},{"a":["b","b"],"b":[]}):
            with self.subTest(graph=graph), self.assertRaises(ValueError):
                plan(graph)
    def test_order_invariant(self):
        graph = {"z":["b"],"b":["a"],"a":[],"c":["a"]}
        r = plan(graph)
        order = {name:i for i,wave in enumerate(r["startup"]) for name in wave}
        for name, deps in graph.items():
            self.assertTrue(all(order[d] < order[name] for d in deps))
