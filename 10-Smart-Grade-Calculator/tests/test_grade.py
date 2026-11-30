import unittest
from grade_logic import calculate
class GradeTests(unittest.TestCase):
    def test_average(self): self.assertEqual(calculate([('A',80),('B',90)])['percentage'],85)
    def test_grade(self): self.assertEqual(calculate([('A',90)])['grade'],'A+')
    def test_fail(self): self.assertFalse(calculate([('A',100),('B',34)])['passed'])
    def test_boundary(self): self.assertTrue(calculate([('A',35)])['passed'])
    def test_empty(self):
        with self.assertRaises(ValueError): calculate([])
    def test_invalid(self):
        for x in [-1,101,'abc','nan','inf']:
            with self.subTest(x=x), self.assertRaises(ValueError): calculate([('A',x)])
    def test_name(self):
        with self.assertRaises(ValueError): calculate([('',50)])
