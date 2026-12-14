import unittest,tempfile
from pathlib import Path
from decimal import Decimal
from currency_logic import convert,SAMPLE,load_cache,save_json
class Tests(unittest.TestCase):
    def test_usd_inr(self): self.assertEqual(convert(100,'USD','INR',SAMPLE),Decimal('8300.00'))
    def test_reverse(self): self.assertEqual(convert(83,'INR','USD',SAMPLE),Decimal('1.00'))
    def test_cross(self): self.assertEqual(convert(92,'EUR','JPY',SAMPLE),Decimal('15000.00'))
    def test_same(self): self.assertEqual(convert('12.34','USD','USD',SAMPLE),Decimal('12.34'))
    def test_invalid(self):
        for a in ['NaN','Infinity','-1','abc','1e20']:
            with self.assertRaises(ValueError): convert(a,'USD','INR',SAMPLE)
    def test_unknown(self):
        with self.assertRaises(ValueError): convert(1,'XYZ','USD',SAMPLE)
    def test_cache(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'rates.json'; self.assertIn('sample',load_cache(p)['label']); save_json(p,{'rates':SAMPLE,'label':'test'}); self.assertEqual(load_cache(p)['label'],'test')
