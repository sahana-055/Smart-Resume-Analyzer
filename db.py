import sqlite3
from datetime import datetime

DB_PATH = 'analyses.db'

CREATE_SQL = '''
CREATE TABLE IF NOT EXISTS analyses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    created_at TEXT,
    data TEXT
)
'''


def get_conn():
    conn = sqlite3.connect(DB_PATH)
    return conn


def init_db():
    conn = get_conn()
    c = conn.cursor()
    c.execute(CREATE_SQL)
    conn.commit()
    conn.close()


def save_analysis(data: dict):
    init_db()
    conn = get_conn()
    c = conn.cursor()
    c.execute('INSERT INTO analyses (created_at, data) VALUES (?,?)', (datetime.utcnow().isoformat(), str(data)))
    conn.commit()
    conn.close()

if __name__ == '__main__':
    init_db()
    print('DB initialized at', DB_PATH)
