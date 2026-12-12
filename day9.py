with open("adventofcode/day9.txt", "r", encoding="utf-8") as file:
    lines = [list(line.strip()) for line in file]

changes = 1

SHAPES = {
    (1, 0, 1, 0): "-",   # Left + Right
    (0, 1, 0, 1): "|",   # Up + Down
    (0, 0, 1, 1): "F",   # Right + Down
    (1, 0, 0, 1): "7",   # Left + Down
    (0, 1, 1, 0): "L",   # Up + Right
    (1, 1, 0, 0): "J",   # Left + Up
}

while changes != 0:
    changes = 0
    for r in range(len(lines)):
        for c in range(len(lines[r])):
            if lines[r][c] == ".":
                possible = []
                if c > 0:
                    if lines[r][c-1] == "-" or lines[r][c-1] == "F" or lines[r][c-1] == "L":
                        possible.append(1)
                    elif lines[r][c-1] == ".":
                        possible.append("?")
                    else:
                        possible.append(0)
                else:
                    possible.append(0)

                if r > 0:
                    if lines[r-1][c] == "|" or lines[r-1][c] == "F" or lines[r-1][c] == "7":
                        possible.append(1)
                    elif lines[r-1][c] == ".":
                        possible.append("?")
                    else:
                        possible.append(0)
                else:
                    possible.append(0)

                try:
                    if lines[r][c+1] == "-" or lines[r][c+1] == "7" or lines[r][c+1] == "J":
                        possible.append(1)
                    elif lines[r][c+1] == ".":
                        possible.append("?")
                    else:
                        possible.append(0)
                except:
                    possible.append(0)

                try:
                    if lines[r+1][c] == "|" or lines[r+1][c] == "L" or lines[r+1][c] == "J":
                        possible.append(1)
                    elif lines[r+1][c] == ".":
                        possible.append("?")
                    else:
                        possible.append(0)
                except:
                    possible.append(0)

                if possible.count(1) == 2:
                    key = tuple(1 if d == 1 else 0 for d in possible)
                    lines[r][c] = SHAPES[key]
                    changes += 1
                elif possible.count(0) == 2:
                    key = tuple(1 if d != 0 else 0 for d in possible)
                    lines[r][c] = SHAPES[key]
                    changes += 1


time = 0

for r in range(len(lines)):
    for c in range(len(lines[r])):
        ts = lines[r][c]
        if ts == "|":
            time += 2 * ((r + 1) + (1000*c))
        elif ts == "-":
            time += 3 * ((r + 1) + (1000*c))
        elif ts == "F":
            time += 5 * ((r + 1) + (1000*c))
        elif ts == "7":
            time += 7 * ((r + 1) + (1000*c))
        elif ts == "L":
            time += 11 * ((r + 1) + (1000*c))
        elif ts == "J":
            time += 13 * ((r + 1) + (1000*c))

print(time)
