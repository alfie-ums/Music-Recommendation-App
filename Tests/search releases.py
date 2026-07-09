import musicbrainzngs as mbz

n = 0
n1 = 0
art = str(input("Please enter an artist "))
mbz.set_useragent("TheRecordIndustry.io", "0.1")


artist_list = mbz.search_artists(query=art,limit=100)['artist-list']
for p in artist_list:
    n1 += 1
    print(n1, p["name"], p["id"])

artist_number = int(input("please choose a search result ")) - 1
num = artist_list[artist_number]

print("Artist:\t\t%s" %  num["name"])

print("failed in finding artists")


release_list = mbz.search_releases(query=num['id'],release_type="album",limit=100,release_status="official")['release-list']
for i in release_list:
    n += 1
    print(release_list)


try:
    release_number = int(input("please enter what release you would like ")) - 1
    title = release_list[release_number]
    print("Album:\t",  title["title"], "id:\t%s" % title["id"])
except:
    print("failed to choose")

try:
    cover_art_b = mbz.get_image(title['id'], coverid='front', size='500')

    from PIL import Image 
    import io 
    image = Image.open(io.BytesIO(cover_art_b)) 
    image.show()
except:
    print("this album has no cover")