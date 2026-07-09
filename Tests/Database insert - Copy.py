
import sqlite3

conn = sqlite3.connect('data.db')
cur = conn.cursor()

Artist = input("Please enter an artist ")
Album = input("Please enter an album ")
Year = int(input("Please enter release year "))
Country = input("Please enter a country e.g GB, US, CA ")
id = input("Please enter an id ")

sql = "INSERT INTO database(Artist, Album, Year, Country, id) VALUES(?, ?, ?, ?, ?)"
conn.execute(sql, [Artist, Album ,Year, Country, id])

conn.commit()