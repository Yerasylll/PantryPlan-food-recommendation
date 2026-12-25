import unittest
from hybrid import Ranker

class Ranking(unittest.TestCase):
    def setUp(self):
        self.m = Ranker({1:{'rice'},2:{'rice','milk'},3:{'rice','egg'},4:{'rice'}},{2:100,3:40})
    def test_filters(self):
        self.assertEqual(self.m.candidates(['rice'],['milk'],[3]),{1,4})
    def test_empty(self):
        self.assertFalse(self.m.candidates([]))
    def test_order(self):
        ids = self.m.candidates(['rice'],['milk'])
        self.assertEqual(self.m.order(ids,['rice'],False),[3,1,4])
        self.assertEqual(self.m.order(ids,['rice']),[1,4,3])
