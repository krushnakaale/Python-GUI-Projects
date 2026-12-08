import unittest
from speech_logic import prepare, counts
class Tests(unittest.TestCase):
    def test_trim(self): self.assertEqual(prepare(' hello ',160,1),('hello',160,1.0))
    def test_empty(self): self.assertRaises(ValueError,prepare,' ',160,1)
    def test_length(self): self.assertRaises(ValueError,prepare,'x'*10001,160,1)
    def test_speed(self): self.assertRaises(ValueError,prepare,'hello',301,1)
    def test_pitch(self): self.assertRaises(ValueError,prepare,'hello',160,0)
    def test_counts(self): self.assertEqual(counts('hello world'),(2,11))
    def test_unicode(self): self.assertEqual(prepare('नमस्कार',160,1)[0],'नमस्कार')
