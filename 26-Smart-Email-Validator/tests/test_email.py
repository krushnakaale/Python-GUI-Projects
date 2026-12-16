import unittest,tempfile
from pathlib import Path
from email_logic import validate,bulk,export
class Tests(unittest.TestCase):
    def test_valid(self): self.assertTrue(validate('demo@example.com'))
    def test_plus(self): self.assertTrue(validate('a+b@example.com'))
    def test_missing(self): self.assertFalse(validate('example.com'))
    def test_dots(self): self.assertFalse(validate('a..b@example.com'))
    def test_domain(self): self.assertFalse(validate('a@-example.com'))
    def test_space(self): self.assertFalse(validate('a b@example.com'))
    def test_duplicate(self): self.assertEqual(bulk('a@example.com\na@EXAMPLE.COM')[1][2],'Duplicate')
    def test_export(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'report.csv'; export(bulk('=a@example.com'),p); self.assertIn("'=a@example.com",p.read_text())
