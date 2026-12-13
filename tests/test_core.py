import unittest
from mcp_catalog_order_receipt import run
fixture = {'baseline': ['a', 'b', 'c'], 'observed': ['a', 'c', 'b', 'd']}
class DomainTests(unittest.TestCase):
    def test_domain_result(self):
        self.assertEqual(run(fixture), {'added': ['d'], 'removed': [], 'common_order_changed': True, 'shared_prefix': 1})
    
    def test_insertion_does_not_count_as_reordering(self):
        result = run({"baseline":["a","b"],"observed":["z","a","b"]})
        self.assertFalse(result["common_order_changed"])
        self.assertEqual(result["shared_prefix"],0)
