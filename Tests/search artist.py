import musicbrainzngs as mbz

n = 0
n1 = 0
art = str(input("Please enter an artist "))
mbz.set_useragent("TheRecordIndustry.io", "0.1")

try:
    artist_list = mbz.search_artists(query=art,limit=100)['artist-list']
    for p in artist_list:
        n1 += 1
        print(n1, p["name"], p["id"])

    artist_number = int(input("please choose an artist ")) - 1
    num = artist_list[artist_number]

    print("Artist:\t\t%s" %  num["name"])
except:
    print("failed in finding artists")
    

try:
    release_list = mbz.browse_releases(artist=num['id'],release_type="album",limit=100,release_status="official")['release-list']
    release_list2 = mbz.browse_releases(artist=num['id'],release_type="album",limit=100,release_status="official",offset=100)['release-list']
    for i in release_list:
        n += 1
        print(n, i["title"], ":" + i["id"])
    for i in release_list2:
        n += 1
        print(n, i["title"], ":" + i["id"])
except:
    print("failed finding albums")

try:
    release_number = int(input("please enter what release you would like ")) - 1
    if release_number <= 100:
        title = release_list[release_number]
        print("Album:\t",  title["title"], "id:\t%s" % title["id"])
    elif release_number > 100:
        release_number = release_number - 100
        title = release_list2[release_number]
        print("Album:\t",  title["title"], "id:\t%s" % title["id"])
except:
    print("failed in choosing")

track = release_list[release_number] 
try:
    cover_art_b = mbz.get_image(track['id'], coverid='front', size='500')

    from PIL import Image 
    import io 
    image = Image.open(io.BytesIO(cover_art_b)) 
    image.show()
except:
    print("this album has no cover")