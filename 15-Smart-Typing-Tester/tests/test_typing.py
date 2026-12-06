import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from typing_logic import metrics, passage, load_history, save_history
class Tests(unittest.TestCase):
    def test_perfect(self): self.assertEqual(metrics('hello','hello',60),dict(wpm=1.0,accuracy=100.0,correct=5,incorrect=0))
    def test_errors(self): self.assertEqual(metrics('abc','axcd',30)['incorrect'],2)
    def test_accuracy(self): self.assertEqual(metrics('abcd','abxx',30)['accuracy'],50)
    def test_empty(self): self.assertEqual(metrics('abc','',0)['wpm'],0)
    def test_passages(self):
        for level in ('Easy','Medium','Hard'): self.assertGreater(len(passage(level)),100)
    def test_history(self):
        with TemporaryDirectory() as d:
            p=Path(d)/'history.json'; self.assertEqual(load_history(p),[]); save_history(p,[{'wpm':20}]); self.assertEqual(load_history(p),[{'wpm':20}])
    def test_corrupt(self):
        with TemporaryDirectory() as d:
            p=Path(d)/'history.json'; p.write_text('bad'); self.assertEqual(load_history(p),[])
