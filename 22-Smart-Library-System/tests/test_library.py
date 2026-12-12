import unittest,sqlite3
from datetime import date
from library_logic import Library
class Tests(unittest.TestCase):
    def setUp(self):
        self.l=Library(':memory:'); self.b=self.l.add_book('Python','Author',1); self.m=self.l.member('Demo')
    def tearDown(self): self.l.db.close()
    def test_search(self): self.assertEqual(len(self.l.books('python')),1)
    def test_issue(self): self.l.issue(self.b,self.m); self.assertEqual(self.l.stats()['issued'],1)
    def test_unavailable(self):
        self.l.issue(self.b,self.m)
        with self.assertRaises(ValueError): self.l.issue(self.b,self.m)
    def test_return(self): self.l.return_book(self.l.issue(self.b,self.m)); self.assertEqual(self.l.stats()['available'],1)
    def test_due(self): self.l.issue(self.b,self.m,date(2020,1,1)); self.assertEqual(self.l.history()[0]['due'],'2020-01-15'); self.assertEqual(self.l.stats()['overdue'],1)
    def test_edit(self): self.l.edit(self.b,'New','Author',2); self.assertEqual(self.l.stats()['available'],2)
    def test_delete(self): self.l.delete(self.b); self.assertEqual(self.l.stats()['titles'],0)
    def test_invalid_member(self):
        with self.assertRaises(sqlite3.IntegrityError): self.l.issue(self.b,999)
