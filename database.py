import sqlite3
con = sqlite3.connect('students.db')
cur = con.cursor()
cur.execute('''
CREATE TABLE IF NOT EXISTS students(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            roll TEXT NOT NULL,
            course TEXT NOT NULL)
            
''')
con.commit()
con.close()
print("Database and Table Created!! ")