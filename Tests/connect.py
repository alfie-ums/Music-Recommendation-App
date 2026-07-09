import sqlite3

conn = sqlite3.connect('data.db')
cur = conn.cursor()
cur.execute('SELECT Artist from database')
print(cur.fetchone())
cur.execute('SELECT Album from database WHERE album="Under My Skin"')
print(cur.fetchone())

