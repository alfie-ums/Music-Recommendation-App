import musicbrainzngs as mbz
mbz.set_useragent("TheRecordIndustry.io", "0.1")


x = input("search: ")

search = mbz.search_areas(query=x)["area-list"]
search1 = search[1]
print("Name:\t\t%s" % search["name"])
