total_pages = 217
each_chapter = 30

total_chapters = total_pages // each_chapter
remanining_pages = total_pages % each_chapter

partial_chapeter = (total_pages+ each_chapter - 1) // each_chapter

print("total chapters:",total_chapters)
print("remaining pages :", remanining_pages)
print("partial chapter:",partial_chapeter)