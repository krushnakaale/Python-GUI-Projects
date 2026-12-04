import unittest
from datetime import date
from age_logic import calculate
class AgeTests(unittest.TestCase):
    def test_exact(self): self.assertEqual(calculate(date(2000,1,1),date(2026,1,1))['years'],26)
    def test_same(self): self.assertEqual(calculate(date(2020,1,1),date(2020,1,1))['total_days'],0)
    def test_future(self):
        with self.assertRaises(ValueError): calculate(date(2027,1,1),date(2026,1,1))
    def test_leap(self): self.assertEqual(calculate(date(2000,2,29),date(2025,2,28))['countdown'],0)
    def test_month_end(self): self.assertEqual(calculate(date(2020,1,31),date(2020,2,29))['months'],1)
    def test_countdown(self): self.assertEqual(calculate(date(2000,12,4),date(2026,12,3))['countdown'],1)
    def test_hours(self): self.assertEqual(calculate(date(2020,1,1),date(2020,1,2))['hours'],24)
