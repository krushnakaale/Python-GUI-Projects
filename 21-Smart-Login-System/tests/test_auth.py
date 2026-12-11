import unittest
from auth_logic import Auth
class Tests(unittest.TestCase):
    def setUp(self):
        self.a=Auth(':memory:'); self.a.register('demo','demo@example.com','ExamplePass123')
    def tearDown(self): self.a.db.close()
    def test_login(self): self.assertEqual(self.a.login('DEMO','ExamplePass123'),('demo','demo@example.com'))
    def test_wrong(self): self.assertIsNone(self.a.login('demo','wrong'))
    def test_duplicate(self):
        with self.assertRaises(ValueError): self.a.register('DEMO','other@example.com','ExamplePass123')
    def test_email(self):
        with self.assertRaises(ValueError): self.a.register('other','bad','ExamplePass123')
    def test_short(self):
        with self.assertRaises(ValueError): self.a.register('other','other@example.com','short')
    def test_change(self):
        self.a.change_password('demo','ExamplePass123','NewExamplePass123'); self.assertIsNone(self.a.login('demo','ExamplePass123')); self.assertIsNotNone(self.a.login('demo','NewExamplePass123'))
    def test_salt(self):
        self.a.register('other','other@example.com','ExamplePass123'); rows=self.a.db.execute('SELECT salt,digest FROM users').fetchall(); self.assertNotEqual(rows[0],rows[1])
    def test_sql_input(self): self.assertIsNone(self.a.login("' OR 1=1 --",'ExamplePass123'))
