fahh = {}

with open("adventofcode/day12.txt", "r", encoding="utf-8") as file:
    for line in file.read().splitlines():
        if "Room" in line:
            fahh[line.split("\"")[1]] = "Test"


print(fahh)

    