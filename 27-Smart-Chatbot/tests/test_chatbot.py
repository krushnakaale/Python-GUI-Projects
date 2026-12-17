import unittest, tempfile
from pathlib import Path
from datetime import datetime
from chatbot import reply,load,save
class Tests(unittest.TestCase):
    def test_greeting(self): self.assertIn('Hello',reply('HELLO'))
    def test_python(self): self.assertIn('language',reply('Python'))
    def test_loop(self): self.assertIn('while',reply('loops'))
    def test_empty(self): self.assertIn('enter',reply(' '))
    def test_unknown(self): self.assertIn('do not know',reply('xyz'))
    def test_time(self): self.assertEqual(reply('time',datetime(2026,1,1,9,30)),'Local time: 09:30')
    def test_date(self): self.assertEqual(reply('date',datetime(2026,1,1)),'Local date: 2026-01-01')
    def test_history(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'history.json'; self.assertEqual(load(p),[]); data=[{'role':'You','text':'hello'}]; save(p,data); self.assertEqual(load(p),data); save(p,[]); self.assertEqual(load(p),[])
