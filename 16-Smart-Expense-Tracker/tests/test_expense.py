import unittest,tempfile
from pathlib import Path
from expense_logic import Ledger
class Tests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup); self.path=Path(self.tmp.name)/'data.json'; self.l=Ledger(self.path)
 def add(self): return self.l.put('Lunch','120.50','Expense','Food','2026-12-01')
 def test_save(self): self.add(); self.assertEqual(len(Ledger(self.path).rows),1)
 def test_summary(self): self.add(); self.l.put('Allowance',500,'Income','Other','2026-12-01'); self.assertEqual(str(self.l.summary()[2]),'379.50')
 def test_edit(self): r=self.add(); self.l.put('Lunch',100,'Expense','Food',r['date'],r['id']); self.assertEqual(len(self.l.rows),1)
 def test_delete(self): self.l.delete(self.add()['id']); self.assertFalse(self.l.rows)
 def test_filter(self): self.add(); self.assertFalse(self.l.filtered('2026-11'))
 def test_category(self): self.add(); self.assertEqual(str(self.l.categories()['Food']),'120.50')
 def test_invalid(self):
  for n in ('NaN','-1','0','1.234'):
   with self.assertRaises(ValueError): self.l.put('X',n,'Expense','Food','2026-12-01')
 def test_export(self): self.add(); p=self.path.with_suffix('.csv'); self.l.export(p); self.assertIn('Lunch',p.read_text())
