import sqlite3

def init_db(db_path="crm.db"):
    conn = sqlite3.connect(db_path)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS tickets
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  user_id TEXT,
                  query TEXT,
                  answer TEXT,
                  context TEXT,
                  compliance TEXT)''')
    conn.commit()
    conn.close()

def log_ticket(user_id, query, answer, context, compliance, db_path="crm.db"):
    conn = sqlite3.connect(db_path)
    c = conn.cursor()
    c.execute("INSERT INTO tickets (user_id, query, answer, context, compliance) VALUES (?,?,?,?,?)",
              (user_id, query, answer, context, compliance))
    conn.commit()
    conn.close()