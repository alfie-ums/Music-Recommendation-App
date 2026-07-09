import musicbrainzngs as mbz

mbz.set_useragent("TheRecordIndustry.io", "0.1")

album = mbz.browse_urls(resource="https://musicbrainz.org/release-group/b0b44108-b4d7-363a-9417-bfaaf0ce9f3f")
print(album)