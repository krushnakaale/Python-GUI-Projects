import unittest,tempfile
from pathlib import Path
from pypdf import PdfWriter,PdfReader
from pdf_logic import merge,page_count
class Tests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup); self.d=Path(self.tmp.name)
        self.a=self.make('a.pdf',100); self.b=self.make('b.pdf',200); self.out=self.d/'out.pdf'
    def make(self,name,width,encrypted=False):
        w=PdfWriter(); w.add_blank_page(width=width,height=300)
        if encrypted:w.encrypt('example')
        p=self.d/name; w.write(p); w.close(); return p
    def test_count(self): self.assertEqual(page_count(self.a),1)
    def test_merge(self): self.assertEqual(merge([self.a,self.b],self.out),2)
    def test_order(self):
        merge([self.b,self.a],self.out); self.assertEqual(PdfReader(self.out).pages[0].mediabox.width,200)
    def test_empty(self):
        with self.assertRaises(ValueError):merge([],self.out)
    def test_same(self):
        with self.assertRaises(ValueError):merge([self.a],self.a)
    def test_existing(self):
        self.out.write_bytes(b'keep')
        with self.assertRaises(FileExistsError):merge([self.a],self.out)
        self.assertEqual(self.out.read_bytes(),b'keep')
    def test_encrypted(self):
        with self.assertRaises(ValueError):page_count(self.make('locked.pdf',100,True))
    def test_invalid(self):
        p=self.d/'bad.pdf';p.write_bytes(b'bad')
        with self.assertRaises(Exception):merge([p],self.out)
        self.assertFalse(self.out.exists())
