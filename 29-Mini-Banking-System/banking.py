import sqlite3
from decimal import Decimal, InvalidOperation
from datetime import datetime, timezone

def cents(value):
    try:
        n = Decimal(str(value))
        if not n.is_finite() or not 0 < n <= 100000000 or n != n.quantize(Decimal('.01')): raise ValueError('Enter a positive amount with at most two decimals')
        return int(n*100)
    except InvalidOperation as e: raise ValueError('Invalid amount') from e

class Bank:
    def __init__(self,path):
        self.db=sqlite3.connect(path)
        self.db.execute('PRAGMA foreign_keys=ON')
        self.db.executescript('CREATE TABLE IF NOT EXISTS accounts(id INTEGER PRIMARY KEY AUTOINCREMENT,name TEXT NOT NULL,balance INTEGER NOT NULL DEFAULT 0 CHECK(balance>=0)); CREATE TABLE IF NOT EXISTS transactions(id INTEGER PRIMARY KEY, account INTEGER REFERENCES accounts(id), kind TEXT, amount INTEGER, time TEXT);')
    def create(self,name):
        if not name.strip() or len(name)>100: raise ValueError('Enter a valid name')
        with self.db: return self.db.execute('INSERT INTO accounts(name) VALUES(?)',(name.strip(),)).lastrowid
    def accounts(self): return self.db.execute('SELECT id,name,balance FROM accounts ORDER BY id').fetchall()
    def balance(self,a):
        row=self.db.execute('SELECT balance FROM accounts WHERE id=?',(a,)).fetchone()
        if row is None: raise ValueError('Account not found')
        return row[0]
    def _change(self,a,n,kind):
        self.balance(a)
        if self.db.execute('UPDATE accounts SET balance=balance+? WHERE id=? AND balance+?>=0',(n,a,n)).rowcount!=1: raise ValueError('Insufficient balance')
        self.db.execute('INSERT INTO transactions(account,kind,amount,time) VALUES(?,?,?,?)',(a,kind,n,datetime.now(timezone.utc).isoformat()))
    def deposit(self,a,value):
        with self.db: self._change(a,cents(value),'Deposit')
    def withdraw(self,a,value):
        with self.db: self._change(a,-cents(value),'Withdrawal')
    def transfer(self,a,b,value):
        if a==b: raise ValueError('Choose different accounts')
        n=cents(value)
        with self.db:
            self._change(a,-n,'Transfer out'); self._change(b,n,'Transfer in')
    def history(self,a): return self.db.execute('SELECT kind,amount,time FROM transactions WHERE account=? ORDER BY id DESC',(a,)).fetchall()
    def close(self): self.db.close()
