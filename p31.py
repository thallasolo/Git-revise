total_items = 73
per_page = 10

print("Full pages: ",total_items // per_page)
print("remaining_items: ",total_items % per_page)

print("total pages required:",(total_items + per_page - 1)// per_page)