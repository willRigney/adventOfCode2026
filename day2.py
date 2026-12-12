inputList = list(input())

order = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
current = 0
target = 0

distance = 0

ordered = {"r": 0, "v": 1, "b": 2, "g": 3, "y": 4, "o": 5}

orderedList = sorted(inputList, key=lambda color: ordered[color])


for color in orderedList:
    target = order[color]
    if current < target:
        distance += target - current
    else:
        distance += target - current + 6
    current = target

print(distance)
