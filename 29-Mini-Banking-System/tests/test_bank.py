import unittest
from banking import Bank,cents
class Tests(unittest.TestCase):
    def setUp(self): self.b=Bank(':memory:'); self.a=self.b.create('Demo A'); self.c=self.b.create('Demo B')
    def tearDown(self): self.b.close()
    def test_create(self): self.assertNotEqual(self.a,self.c)
    def test_deposit(self): self.b.deposit(self.a,'12.34'); self.assertEqual(self.b.balance(self.a),1234)
    def test_withdraw(self): self.b.deposit(self.a,10); self.b.withdraw(self.a,3); self.assertEqual(self.b.balance(self.a),700)
    def test_insufficient(self):
        with self.assertRaises(ValueError): self.b.withdraw(self.a,1)
    def test_transfer(self): self.b.deposit(self.a,10); self.b.transfer(self.a,self.c,4); self.assertEqual((self.b.balance(self.a),self.b.balance(self.c)),(600,400))
    def test_rollback(self):
        self.b.deposit(self.a,10)
        with self.assertRaises(ValueError): self.b.transfer(self.a,999,4)
        self.assertEqual(self.b.balance(self.a),1000); self.assertEqual(len(self.b.history(self.a)),1)
    def test_invalid(self):
        for x in ['NaN','-1','0','1.001','abc']:
            with self.assertRaises(ValueError): cents(x)
    def test_history(self): self.b.deposit(self.a,5); self.assertEqual(self.b.history(self.a)[0][:2],('Deposit',500))
