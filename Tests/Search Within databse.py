import sqlite3

conn = sqlite3.connect('data.db')
cur = conn.cursor()

select = input("""Search by: 
Artist,
Album, 
Year,  
Country,  
id, 
or print the full list """)

if select == "Artist":
    art = input("please enter an artist ")
    sql = "SELECT * FROM database WHERE artist = '%s'" % art
    cur.execute(sql)
    rows = cur.fetchall()
    for row in rows:
        print(row)
elif select == "Album":
    alb = input("Please enter album ")
    sql = "SELECT * FROM database WHERE Album = '%s'" % alb
    cur.execute(sql)
    rows = cur.fetchall()
    for row in rows:
        print(row)
elif select == "Year":
    yr = input("Please enter release year ")
    sql = "SELECT * FROM database WHERE Year = '%s'" % yr
    cur.execute(sql)
    rows = cur.fetchall()
    for row in rows:
        print(row)
elif select == "Country":
    cntry = input("Please enter Country e.g GB, US, CA ")
    sql = "SELECT * FROM database WHERE Country = '%s'" % cntry
    cur.execute(sql)
    rows = cur.fetchall()
    for row in rows:
        print(row)
elif select == "id":
    id = int(input("Please enter id "))
    sql = "SELECT * FROM database WHERE id = '%s'" % id
    cur.execute(sql)
    rows = cur.fetchall()
    for row in rows:
        print(row)
elif select == "print all":
    sql = "SELECT * FROM database"
    cur.execute(sql)
    rows = cur.fetchall()
    for row in rows:
        print(row)