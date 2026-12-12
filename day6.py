from collections import defaultdict

with open("day6.txt", "r", encoding="utf-8") as file:
    lines = file.read().splitlines()

contents = defaultdict(set)

for line in lines:
    if not line.strip():
        continue

    left, neighborsstr = line.split("-")

    neighbors = neighborsstr.split(",")

    for neighbor in neighbors:
        contents[left].add(neighbor)
        contents[neighbor].add(left)

print("test")


while len(contents) > 1:
    corner = []
    edges = []

    for key in contents:
        if contents[key] is not None:
            if len(contents[key]) == 2:
                corner.append(key)
            elif len(contents[key]) == 3:
                edges.append(key)

    for light in corner:
        for item in contents:
            if contents[item] is not None:
                contents[item].discard(light)
        contents.pop(light)

    for light in edges:
        for item in contents:
            if contents[item] is not None:
                contents[item].discard(light)
        contents.pop(light)

    

print(contents)