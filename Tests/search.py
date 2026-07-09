
import musicbrainzngs as mbz

mbz.set_useragent("TheRecordIndustry.io", "0.1")

name = "0103c1cc-4a09-4a5d-a344-56ad99a77193"
try:
    result = mbz.get_artist_by_id(name)
except:
    print("no")
else:
    artist = result["artist"]
    print("name:\t\t%s" % artist["name"])
    print("sort name:\t%s" % artist["sort-name"])