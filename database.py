import sqlite3
from crypto import encrypt, decrypt

DB_FILE = 'vault.db'

def init_db():
    conn = sqlite3.connect(DB_FILE)
    conn.execute('''
                 CREATE TABLE IF NOT EXISTS entries (
                 id INTEGER PRIMARY KEY AUTOINCREMENT,
                 category TEXT NOT NULL,
                 website TEXT NOT NULL,
                 username TEXT NOT NULL,
                 password TEXT NOT NULL
                 )
                 ''')
    conn.commit()
    conn.close()

def add_entry(category, website, username, password, key):
    enc_password = encrypt(password, key)
    conn = sqlite3.connect(DB_FILE)
    conn.execute(
        'INSERT INTO entries (category, website, username, password) VALUES (?, ?, ?, ?)',
        (category, website, username, enc_password)
    )
    conn.commit()
    conn.close()

def get_entries(key):
    conn = sqlite3.connect(DB_FILE)
    rows = conn.execute(
        'SELECT id, category, website, username, password FROM entries ORDER BY category'
    ).fetchall()
    conn.close()
    result = []
    for row in rows:
        try:
            decrypted = decrypt(row[4], key)
            result.append((row[0], row[1], row[2], row[3], decrypted))
        except Exception:
            result.append((row[0], row[1], row[2], row[3], "[decryption failed]"))
    return result

def delete_entry(entry_id):
    conn = sqlite3.connect(DB_FILE)
    conn.execute(
        'DELETE FROM entries WHERE id = ?', (entry_id,)
    )
    conn.commit()
    conn.close()


def search_entries(keyword, key):
    conn = sqlite3.connect(DB_FILE)
    rows = conn.execute(
        'SELECT id, category, website, username, password FROM entries WHERE website LIKE ?',
        (f'%{keyword}%',)
    ).fetchall()
    conn.close()
    result = []
    for row in rows:
        try:
            decrypted = decrypt(row[4], key)
            result.append((row[0], row[1], row[2], row[3], decrypted))
        except Exception:
            result.append((row[0], row[1], row[2], row[3], "[decryption failed]"))
    return result
