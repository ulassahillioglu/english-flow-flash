import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), 'data', 'words.db')

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = get_db()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS words (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            word TEXT NOT NULL,
            type TEXT NOT NULL,
            tier TEXT NOT NULL,
            completed INTEGER DEFAULT 0
        )
    ''')
    conn.execute('''
        CREATE TABLE IF NOT EXISTS word_data (
            word_id INTEGER PRIMARY KEY,
            input1 TEXT DEFAULT '',
            input2 TEXT DEFAULT '',
            input3 TEXT DEFAULT '',
            notes TEXT DEFAULT '',
            FOREIGN KEY (word_id) REFERENCES words(id)
        )
    ''')
    conn.commit()
    conn.close()

def get_words(page, per_page, search, tier_filter, type_filter):
    conn = get_db()
    query = "SELECT w.*, wd.input1, wd.input2, wd.input3, wd.notes FROM words w LEFT JOIN word_data wd ON w.id = wd.word_id WHERE 1=1"
    params = []
    
    if search:
        query += " AND w.word LIKE ?"
        params.append(f'%{search}%')
    if tier_filter and tier_filter != 'all':
        query += " AND w.tier = ?"
        params.append(tier_filter)
    if type_filter and type_filter != 'all':
        query += " AND w.type = ?"
        params.append(type_filter)
    
    # Get total count
    count_query = query.replace("SELECT w.*, wd.input1, wd.input2, wd.input3, wd.notes", "SELECT COUNT(*)")
    total = conn.execute(count_query, params).fetchone()[0]
    
    # Add pagination
    query += " ORDER BY w.id LIMIT ? OFFSET ?"
    params.append(per_page)
    params.append((page - 1) * per_page)
    
    rows = conn.execute(query, params).fetchall()
    conn.close()
    return rows, total

def get_word(word_id):
    conn = get_db()
    row = conn.execute('''
        SELECT w.*, wd.input1, wd.input2, wd.input3, wd.notes 
        FROM words w 
        LEFT JOIN word_data wd ON w.id = wd.word_id 
        WHERE w.id = ?
    ''', (word_id,)).fetchone()
    conn.close()
    return row

def get_adjacent_words(word_id):
    conn = get_db()
    prev = conn.execute('SELECT MAX(id) FROM words WHERE id < ?', (word_id,)).fetchone()[0]
    next = conn.execute('SELECT MIN(id) FROM words WHERE id > ?', (word_id,)).fetchone()[0]
    conn.close()
    return (prev, next)

def save_word_data(word_id, input1, input2, input3, notes):
    conn = get_db()
    conn.execute('''
        INSERT INTO word_data (word_id, input1, input2, input3, notes)
        VALUES (?, ?, ?, ?, ?)
        ON CONFLICT(word_id) DO UPDATE SET
            input1 = excluded.input1,
            input2 = excluded.input2,
            input3 = excluded.input3,
            notes = excluded.notes
    ''', (word_id, input1, input2, input3, notes))
    conn.execute('UPDATE words SET completed = 1 WHERE id = ?', (word_id,))
    conn.commit()
    conn.close()

def clear_word_data(word_id):
    conn = get_db()
    conn.execute('''
        UPDATE word_data SET input1 = '', input2 = '', input3 = '', notes = '' WHERE word_id = ?
    ''', (word_id,))
    conn.execute('UPDATE words SET completed = 0 WHERE id = ?', (word_id,))
    conn.commit()
    conn.close()

def get_completed_words(page, per_page):
    conn = get_db()
    
    total = conn.execute(
        'SELECT COUNT(*) FROM words WHERE completed = 1'
    ).fetchone()[0]
    
    rows = conn.execute(
        '''SELECT w.*, wd.input1, wd.input2, wd.input3, wd.notes
           FROM words w 
           LEFT JOIN word_data wd ON w.id = wd.word_id 
           WHERE w.completed = 1
           ORDER BY w.id
           LIMIT ? OFFSET ?''',
        (per_page, (page - 1) * per_page)
    ).fetchall()
    
    conn.close()
    return rows, total
