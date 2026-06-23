import json
import sys
import os
sys.path.insert(0, os.path.dirname(__file__))
from database import init_db, get_db

def seed():
    print("Initializing database...")
    init_db()
    
    with open('words.json', 'r') as f:
        words = json.load(f)
    
    conn = get_db()
    print(f"Found {len(words)} words to insert")
    
    for word in words:
        # Check for duplicates
        existing = conn.execute('SELECT id FROM words WHERE word = ?', (word['word'],)).fetchone()
        if not existing:
            conn.execute('''
                INSERT INTO words (word, type, tier, completed)
                VALUES (?, ?, ?, 0)
            ''', (word['word'], word['type'], word['tier']))
            # Get the new word's id
            word_id = conn.execute('SELECT last_insert_rowid()').fetchone()[0]
            # Insert empty word_data
            conn.execute('''
                INSERT INTO word_data (word_id, input1, input2, input3, notes)
                VALUES (?, '', '', '', '')
            ''', (word_id,))
            print(f"  + {word['word']}")
        else:
            print(f"  - {word['word']} (duplicate, skipped)")
    
    conn.commit()
    conn.close()
    print("Seeding complete!")

if __name__ == '__main__':
    seed()
