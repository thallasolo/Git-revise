inventory = {"pen": 10, "notebook": 5, "eraser": 20, "marker": 3, "scale": 8}
lowest_qanity = None
low_item = None

for item in inventory:
    if lowest_qanity is None or inventory[item] < lowest_qanity:
        lowest_qanity = inventory[item]
        low_item = item
print(lowest_qanity,low_item)