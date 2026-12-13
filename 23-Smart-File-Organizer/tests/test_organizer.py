import unittest,tempfile
from pathlib import Path
from organizer import category,scan,organize,undo
class Tests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory(); self.p=Path(self.tmp.name); (self.p/'a.txt').write_text('hello')
 def tearDown(self): self.tmp.cleanup()
 def test_category(self): self.assertEqual(category('A.PNG'),'Images')
 def test_unknown(self): self.assertEqual(category('x.xyz'),'Other')
 def test_scan(self): self.assertEqual(len(scan(self.p)),1)
 def test_copy(self):
  organize(self.p); self.assertTrue((self.p/'a.txt').exists()); self.assertEqual((self.p/'Organized/Documents/a.txt').read_text(),'hello')
 def test_move_undo(self):
  organize(self.p,True); self.assertFalse((self.p/'a.txt').exists()); undo(self.p); self.assertEqual((self.p/'a.txt').read_text(),'hello')
 def test_collision(self):
  d=self.p/'Organized/Documents'; d.mkdir(parents=True); (d/'a.txt').write_text('old'); organize(self.p); self.assertEqual((d/'a_1.txt').read_text(),'hello'); self.assertEqual((d/'a.txt').read_text(),'old')
 def test_changed_output(self):
  organize(self.p); (self.p/'Organized/Documents/a.txt').write_text('changed'); self.assertRaises(ValueError,undo,self.p)
 def test_copy_undo(self):
  organize(self.p); undo(self.p); self.assertTrue((self.p/'a.txt').exists()); self.assertFalse((self.p/'Organized/Documents/a.txt').exists())
