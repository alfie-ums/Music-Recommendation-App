import musicbrainzngs as mbz

mbz.set_useragent("TheRecordIndustry.io", "0.1")


release_list = mbz.browse_releases(artist="",release_type="album",limit=100,release_status="official")['release-list']
print(release_list)