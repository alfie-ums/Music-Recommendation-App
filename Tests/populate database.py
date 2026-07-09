import sqlite3
import musicbrainzngs as mbz

mbz.set_useragent("TheRecordIndustry.io", "0.1")
conn = sqlite3.connect('data.db')
cur = conn.cursor()
n = 0
n1 = 0
offSet = 0
running = True

while running == True:
    for i in range(0,10000):
        artist_list = mbz.search_artists(query="john",limit=100,offset=offSet)['artist-list']
        offSet += 100
        for a in artist_list:
            print(n, a["name"], a["id"])
            n += 1
            if n >= 1000:
                running = False
    break 