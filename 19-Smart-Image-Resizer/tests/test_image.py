import unittest,tempfile
from pathlib import Path
from PIL import Image
from image_logic import dimensions,resize_image
class Tests(unittest.TestCase):
 def test_ratio(self): self.assertEqual(dimensions(800,400,200,200),(200,100))
 def test_exact(self): self.assertEqual(dimensions(800,400,200,200,False),(200,200))
 def test_invalid(self):
  with self.assertRaises(ValueError): dimensions(800,400,0,200)
 def test_limit(self):
  with self.assertRaises(ValueError): dimensions(800,400,9000,200)
 def test_formats(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/'a.png'; Image.new('RGBA',(100,50),(255,0,0,100)).save(p)
   for ext in ['png','jpg','webp']:
    q=Path(d)/('b.'+ext); self.assertEqual(resize_image(p,q,40,40),(40,20))
    with Image.open(q) as im:self.assertEqual(im.size,(40,20))
 def test_overwrite(self):
  with self.assertRaises(ValueError): resize_image('a.png','a.png',20,20)
 def test_quality(self):
  with self.assertRaises(ValueError): resize_image('a.png','b.png',20,20,quality=0)
