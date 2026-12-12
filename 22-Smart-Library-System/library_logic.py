import sqlite3
from datetime import date,timedelta
class Library:
    def __init__(self,path):
        self.db=sqlite3.connect(path)
        self.db.row_factory=sqlite3.Row
        self.db.execute('PRAGMA foreign_keys=ON')
        self.db.executescript('''CREATE TABLE IF NOT EXISTS books(id INTEGER PRIMARY KEY,title TEXT NOT NULL,author TEXT NOT NULL,copies INTEGER CHECK(copies>0)); CREATE TABLE IF NOT EXISTS members(id INTEGER PRIMARY KEY,name TEXT NOT NULL); CREATE TABLE IF NOT EXISTS loans(id INTEGER PRIMARY KEY,book INTEGER REFERENCES books(id),member INTEGER REFERENCES members(id),issued TEXT,due TEXT,returned TEXT);''')
    def add_book(self,title,author,copies):
        if not title.strip() or not author.strip() or int(copies)<1: raise ValueError('Enter title, author and positive copies')
        with self.db: return self.db.execute('INSERT INTO books(title,author,copies) VALUES(?,?,?)',(title.strip(),author.strip(),int(copies))).lastrowid
    def books(self,search=''):
        return self.db.execute('SELECT b.*, copies-(SELECT count(*) FROM loans WHERE book=b.id AND returned IS NULL) available FROM books b WHERE title LIKE ? OR author LIKE ? ORDER BY title',('%'+search+'%','%'+search+'%')).fetchall()
    def edit(self,id,title,author,copies):
        active=self.db.execute('SELECT count(*) FROM loans WHERE book=? AND returned IS NULL',(id,)).fetchone()[0]
        if not title.strip() or not author.strip() or int(copies)<max(1,active): raise ValueError('Invalid details or copies below active loans')
        with self.db: self.db.execute('UPDATE books SET title=?,author=?,copies=? WHERE id=?',(title,author,int(copies),id))
    def delete(self,id):
        with self.db: self.db.execute('DELETE FROM books WHERE id=?',(id,))
    def member(self,name):
        if not name.strip(): raise ValueError('Name required')
        with self.db: return self.db.execute('INSERT INTO members(name) VALUES(?)',(name.strip(),)).lastrowid
    def issue(self,book,member,today=None):
        today=today or date.today()
        with self.db:
            self.db.execute('BEGIN IMMEDIATE')
            row=self.db.execute('SELECT copies-(SELECT count(*) FROM loans WHERE book=? AND returned IS NULL) FROM books WHERE id=?',(book,book)).fetchone()
            if not row or row[0]<1: raise ValueError('Book unavailable')
            return self.db.execute('INSERT INTO loans(book,member,issued,due) VALUES(?,?,?,?)',(book,member,today.isoformat(),(today+timedelta(days=14)).isoformat())).lastrowid
    def return_book(self,id,today=None):
        with self.db:
            if not self.db.execute('UPDATE loans SET returned=? WHERE id=? AND returned IS NULL',((today or date.today()).isoformat(),id)).rowcount: raise ValueError('Active loan not found')
    def history(self):
        return self.db.execute('SELECT l.*,b.title,m.name FROM loans l JOIN books b ON b.id=l.book JOIN members m ON m.id=l.member ORDER BY l.id DESC').fetchall()
    def stats(self):
        rows=self.books(); loans=self.history(); active=[x for x in loans if not x['returned']]
        return dict(titles=len(rows),available=sum(x['available'] for x in rows),issued=len(active),overdue=sum(x['due']<date.today().isoformat() for x in active))
