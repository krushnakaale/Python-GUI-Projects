import unittest
from timer_logic import Timer
class Tests(unittest.TestCase):
    def setUp(self):
        self.now=0; self.t=Timer(lambda:self.now); self.t.configure(0,1,0)
    def test_format(self): self.assertEqual(self.t.display(),'00:01:00')
    def test_start(self):
        self.t.start(); self.now=12; self.assertEqual(self.t.remaining(),48)
    def test_pause(self):
        self.t.start(); self.now=10; self.t.pause(); self.now=30; self.assertEqual(self.t.remaining(),50)
    def test_resume(self):
        self.t.start(); self.now=10; self.t.pause(); self.now=30; self.t.start(); self.now=40; self.assertEqual(self.t.remaining(),40)
    def test_finish(self):
        self.t.start(); self.now=100; self.assertEqual(self.t.remaining(),0)
    def test_reset(self):
        self.t.start(); self.now=20; self.t.reset(); self.assertEqual(self.t.remaining(),60)
    def test_invalid(self):
        with self.assertRaises(ValueError): self.t.configure(0,60,0)
