votes = ["ram", "shyam", "ram", "hari", "shyam", "ram", "hari", "hari", "ram", "shyam"]
count = {}
Tri = {}
for vote in votes:
    if vote in count:
        count[vote] += 1
    else:
        count[vote] = 1
print(count)

highest_votes = 0
candidate = None

for vote in count:
    if count[vote]  > highest_votes:
        highest_votes = count[vote]
        candidate = vote
    if count[vote] >= 3:
        Tri[vote]= count[vote]

print(Tri)


print(f"Winner:{candidate},Highest votes : {highest_votes}" )
total_votes = sum(count.values())
print(total_votes)
