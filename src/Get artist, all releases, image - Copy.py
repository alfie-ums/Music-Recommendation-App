import musicbrainzngs as mbz
import sqlite3


#connect to the database
conn = sqlite3.connect('data.db')
cur = conn.cursor()


#defining variables and settings useragent
searchLocation = input("Where would you like to search? Web or Database ")
n = 0
n1 = 0
art = str(input("Please enter an artist "))
mbz.set_useragent("TheRecordIndustry.io", "0.1")


if searchLocation == "web":
    #search for artists
    artist_list = mbz.search_artists(query=art,limit=100)['artist-list']
    #prints the search results in a numbered list
    for p in artist_list:
        n1 += 1
        print(n1, p["name"], p["id"])

    #allows the user to choose from the search results
    artist_number = int(input("please choose a search result ")) - 1
    num = artist_list[artist_number]

    print("Artist:\t\t%s" %  num["name"])

    #prints album releases from that artist in a numbered list
    release_list = mbz.browse_releases(artist=num['id'],release_type="album",limit=100,release_status="official",includes="media")['release-list']
    for i in release_list:
        n += 1
        print(n, i["title"], ":" + i["id"])

    #allows the user to choose from the album list
    try:
        release_number = int(input("please enter what release you would like ")) - 1
        title = release_list[release_number]
        print("Album:\t",  title["title"], "Date:", title["date"], "Country:", title["country"], "id:", title["id"])
    except:
        print("failed to choose")


    #prints the album cover
    try:
        cover_art_b = mbz.get_image(title['id'], coverid='front', size='500')

        from PIL import Image 
        import io 
        image = Image.open(io.BytesIO(cover_art_b)) 
        image.show()
    except:
        print("this album has no cover")

elif searchLocation == "database":
    cur.execute(f'SELECT Artist from database WHERE {art}')
    print(cur.fetchone())
    
    
    
    
    
    cur.execute('SELECT Album from database WHERE album="Under My Skin"')
    print(cur.fetchone())

else:
    print("failed to run")