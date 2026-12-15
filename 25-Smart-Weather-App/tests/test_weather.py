import unittest,tempfile
from pathlib import Path
from unittest.mock import patch
from weather_logic import *
class Tests(unittest.TestCase):
    def test_celsius(self):self.assertEqual(temperature(20),'20.0 °C')
    def test_fahrenheit(self):self.assertEqual(temperature(20,True),'68.0 °F')
    def test_clear(self):self.assertEqual(condition(0),'Clear')
    def test_rain(self):self.assertEqual(condition(63),'Rain')
    def test_unknown(self):self.assertEqual(condition(-1),'Unknown')
    def test_empty(self):
        with self.assertRaises(ValueError):search(' ')
    def test_search(self):
        with patch('weather_logic.request',return_value={'results':[{'name':'Nagpur'}]}):self.assertEqual(search('Nagpur')[0]['name'],'Nagpur')
    def test_cache(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'cache.json'; save(p,{'a':1}); self.assertEqual(load(p),{'a':1})
