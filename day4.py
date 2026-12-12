with open("day4.txt", "r", encoding="utf-8") as file:
    lines = [line.strip() for line in file]

newstring = ""

for line in lines:
    newstring += line

print(len(newstring))

minInstructions = 0



for k in range(1, len(newstring) + 1):
        valid = True
        for offset in range(k):
            group = newstring[offset::k]
            for color in group:
                if color == "?":
                    group = group.replace(color, "")
            if len(set(group)) > 1:
                valid = False
                break
        if valid:
            minInstructions += k
            break

print(minInstructions)