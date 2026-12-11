import sqlite3, hashlib, secrets, hmac, re

class Auth:
    def __init__(self, path):
        self.db = sqlite3.connect(path)
        self.db.execute('CREATE TABLE IF NOT EXISTS users (username TEXT PRIMARY KEY COLLATE NOCASE, email TEXT UNIQUE COLLATE NOCASE, salt BLOB NOT NULL, digest BLOB NOT NULL)')
    @staticmethod
    def digest(password, salt):
        return hashlib.pbkdf2_hmac('sha256', password.encode(), salt, 600000)
    def register(self, username, email, password):
        username, email = username.strip(), email.strip()
        if not re.fullmatch(r'[A-Za-z0-9_]{3,32}', username): raise ValueError('Username: 3-32 letters, digits or underscores')
        if not re.fullmatch(r'[^\s@]+@[^\s@]+\.[^\s@]+', email) or len(email)>254: raise ValueError('Invalid email')
        self.validate_password(password)
        salt = secrets.token_bytes(16)
        try:
            with self.db: self.db.execute('INSERT INTO users VALUES (?,?,?,?)',(username,email,salt,self.digest(password,salt)))
        except sqlite3.IntegrityError: raise ValueError('Username or email already exists') from None
    @staticmethod
    def validate_password(password):
        if not 12 <= len(password) <= 256: raise ValueError('Password must contain 12-256 characters')
    def login(self, username, password):
        if len(password)>256: return None
        row=self.db.execute('SELECT * FROM users WHERE username=?',(username.strip(),)).fetchone()
        salt=row[2] if row else bytes(16)
        digest=self.digest(password,salt)
        if row and hmac.compare_digest(digest,row[3]): return row[:2]
        return None
    def change_password(self, username, old, new):
        if not self.login(username,old): raise ValueError('Incorrect current password')
        self.validate_password(new)
        salt=secrets.token_bytes(16)
        with self.db: self.db.execute('UPDATE users SET salt=?,digest=? WHERE username=?',(salt,self.digest(new,salt),username))
