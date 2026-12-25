import unittest
from core import DATA,rank,grocery

class Checks(unittest.TestCase):
    def test_adversarial(self):
        for j in range(20):
            p = ['grain'+str(j),'sauce'+str(j%10)]
            b = ['topping'+str(j%5)]
            counts = {i:1000000 if b[0] in row else i for i,row in DATA.items()}
            cards = rank(p,b,counts)
            self.assertEqual(len(cards),10)
            self.assertEqual(len({c['id'] for c in cards}),10)
            for c in cards:
                row = DATA[c['id']]
                self.assertNotIn(b[0],row)
                self.assertTrue(c['matches'])
                self.assertEqual(c['matches'],sorted(set(row)&set(p)))
                self.assertEqual(c['excluded'],b)
        print('20 cases, 200 cards, 0 violations, 200 exact reasons')

    def test_empty(self):
        self.assertEqual(rank([],[],{}),[])
        self.assertEqual(rank(['grain0'],['topping'+str(i) for i in range(5)],{}),[])

    def test_plan(self):
        self.assertEqual(grocery([0,1]),dict(grain0=2,sauce0=2,topping0=1,topping1=1))
        self.assertRaises(ValueError,grocery,[0]*15)

    def test_unknown(self):
        self.assertRaises(ValueError,rank,['unknown'],[],{})
