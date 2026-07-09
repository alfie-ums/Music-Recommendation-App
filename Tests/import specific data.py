import musicbrainzngs as mbz

mbz.set_useragent("TheRecordIndustry.io", "0.1")

artist_list = mbz.search_artists(query='Avril Lavigne')['artist-list']
red_sovine = artist_list[0] 
print(red_sovine)

release_list = mbz.browse_releases(artist=red_sovine['id'])['release-list']
print(release_list)

phantom_309 = release_list[4] 
cover_art_b = mbz.get_image(phantom_309['id'], coverid='front', size='500')

from PIL import Image 
import io 
image = Image.open(io.BytesIO(cover_art_b)) 
image.show()