import unittest,tempfile
from pathlib import Path
from contact_logic import ContactBook
class Tests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup); self.path=Path(self.tmp.name)/'contacts.json'; self.b=ContactBook(self.path)
    def test_add_reload(self):
        self.b.put('Demo','12345'); self.assertEqual(ContactBook(self.path).contacts[0]['name'],'Demo')
    def test_edit(self):
        c=self.b.put('Demo','12345'); self.b.put('New','12345',id=c['id']); self.assertEqual(len(self.b.contacts),1)
    def test_search(self):
        self.b.put('Demo','12345',category='Work'); self.assertEqual(len(self.b.search('demo','Work')),1)
    def test_favorite(self):
        c=self.b.put('Demo','12345'); self.b.favorite(c['id']); self.assertEqual(len(self.b.search(category='Favorites')),1)
    def test_delete(self):
        c=self.b.put('Demo','12345'); self.b.delete(c['id']); self.assertFalse(self.b.contacts)
    def test_validation(self):
        with self.assertRaises(ValueError):self.b.put('','abc')
    def test_export(self):
        self.b.put('Demo','12345'); p=self.path.with_suffix('.csv'); self.b.export(p); self.assertIn('Demo',p.read_text())
