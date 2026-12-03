import unittest, random
from dice_logic import DiceSession
class Tests(unittest.TestCase):
    def test_bounds(self):
        s=DiceSession(random.Random(3))
        for sides in (4,6,8,12,20):
            for _ in range(100):
                self.assertTrue(all(1<=v<=sides for v in s.roll(sides,6)))
    def test_count(self):
        self.assertEqual(len(DiceSession().roll(6,3)),3)
    def test_invalid(self):
        for args in [(7,1),(6,0),(6,7),(6,1.5)]:
            with self.assertRaises(ValueError): DiceSession().roll(*args)
    def test_stats(self):
        s=DiceSession(random.Random(4)); a=sum(s.roll()); b=sum(s.roll())
        self.assertEqual(s.stats(),(2,(a+b)/2,max(a,b)))
    def test_reset(self):
        s=DiceSession(); s.roll(); s.reset(); self.assertEqual(s.stats(),(0,0,0))
    def test_seed(self):
        self.assertEqual(DiceSession(random.Random(1)).roll(),DiceSession(random.Random(1)).roll())
