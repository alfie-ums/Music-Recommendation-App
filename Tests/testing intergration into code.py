import sqlite3
import musicbrainzngs as mbz

conn = sqlite3.connect('data.db')
cur = conn.cursor()

n = 0
n1 = 0
alb = str(input("Please enter an album "))

mbz.set_useragent("TheRecordIndustry.io", "0.1")

ba = mbz.browse_releases(release_type="album")["recording-list"]
print(ba)





Artist = 1
Album = 2
Year = 3
Country = input("Please enter a country e.g GB, US, CA ")
id = input("Please enter an id ")

sql = "INSERT INTO database(Artist, Album, Year, Country, id) VALUES(?, ?, ?, ?, ?)"
conn.execute(sql, [Artist, Album ,Year, Country, id])

conn.commit()