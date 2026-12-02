import unittest,tempfile
from note_logic import Notes,stats
class TestNotes(unittest.TestCase):
    def setUp(self): self.tmp=tempfile.TemporaryDirectory(); self.n=Notes(self.tmp.name)
    def tearDown(self): self.tmp.cleanup()
    def test_save(self): self.n.save('Demo','Hello'); self.assertEqual(self.n.read('Demo'),'Hello')
    def test_unicode(self): self.n.save('Demo','नमस्कार'); self.assertEqual(self.n.read('Demo'),'नमस्कार')
    def test_search(self): self.n.save('Demo',''); self.assertEqual(self.n.list('dem'),['Demo'])
    def test_rename(self): self.n.save('A','x'); self.n.rename('A','B'); self.assertEqual(self.n.read('B'),'x')
    def test_delete(self): self.n.save('A',''); self.n.delete('A'); self.assertEqual(self.n.list(),[])
    def test_invalid(self):
        with self.assertRaises(ValueError): self.n.path('../bad')
    def test_stats(self): self.assertEqual(stats('Hello world\nPython'),(3,18,2))
