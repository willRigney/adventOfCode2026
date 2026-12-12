from collections import deque


fahh = {}
call = None
thing1 = []
thing2 = []

with open("day12.txt", "r", encoding="utf-8") as file:
    for line in file.read().splitlines():
        line = line.strip()

        if not line:
            continue

        if "Room" in line:
            if call is not None:
                fahh[call] = [thing1, thing2]
            call = line.split('"')[1]
            thing1 = []
            thing2 = []
        elif "." in line or "#" in line:
            thing2.append(line)
        else:
            thing1.append(line)

if call is not None:
    fahh[call] = [thing1, thing2]


def distances(mundane):
    n = len(mundane)
    doors = {}

    for i in range(n):
        if mundane[0][i] == '.':
            doors['N'] = (0, i)
        if mundane[n - 1][i] == '.':
            doors['S'] = (n - 1, i)
        if mundane[i][0] == '.': 
            doors['W'] = (i, 0)
        if mundane[i][n - 1] == '.': 
            doors['E'] = (i, n - 1)

    pair = {}

    for startDir, startPos in doors.items():
        queue = deque([(startPos[0], startPos[1], 0)])
        visited = {startPos}
        coords = {}

        while queue:
            r, c, d = queue.popleft()
            coords[(r,c)] = d

            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 < n and (nr, nc) not in visited:
                    if mundane[nr][nc] == ".":
                        visited.add((nr, nc))
                        queue.append(nr, nc, d + 1)

        for endDir, endPos in doors.items():
            if startDir != endDir and endPos in coords:
                pair[(startDir, endDir)] = coords[endPos]

    return pair

print(distances(fahh["s"][0]))