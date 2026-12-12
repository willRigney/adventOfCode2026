from collections import deque
import heapq


fahh = {}
call = None
grids = []
current_grid = []

with open("day12.txt", "r", encoding="utf-8") as file:
    for line in file.read().splitlines():
        line = line.strip()
        if not line:
            if current_grid:
                grids.append(current_grid)
                current_grid = []
            continue

        if line.startswith("Room "):
            if call is not None:
                if current_grid:
                    grids.append(current_grid)
                fahh[call] = grids
            call = line.split('"')[1]
            grids = []
            current_grid = []
        else:
            current_grid.append(line)

if call is not None:
    if current_grid:
        grids.append(current_grid)
    fahh[call] = grids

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
                rows = len(mundane)
                cols = len(mundane[0])
                if 0 <= nr < n and 0 < n and (nr, nc) not in visited:
                    if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in visited:
                        if mundane[nr][nc] == ".":
                            visited.add((nr, nc))
                            queue.append((nr, nc, d + 1))

        for endDir, endPos in doors.items():
            if startDir != endDir and endPos in coords:
                pair[(startDir, endDir)] = coords[endPos]

    return pair



def contract_room(rec_grid, prev_dist):
    m = len(rec_grid)
    
    outer_doors = {
        'N': [(0, c, 'N') for c in range(m)],
        'S': [(m - 1, c, 'S') for c in range(m)],
        'W': [(r, 0, 'W') for r in range(m)],
        'E': [(r, m - 1, 'E') for r in range(m)],
    }
    
    mid = m // 2
    entry_nodes = {
        'N': (0, mid, 'N'),
        'S': (m - 1, mid, 'S'),
        'W': (mid, 0, 'W'),
        'E': (mid, m - 1, 'E'),
    }
    
    new_dist = {}
    
    for start_dir, start_node in entry_nodes.items():
        pq = [(0, start_node)]
        best = {start_node: 0}
        
        while pq:
            d, (r, c, dir_name) = heapq.heappop(pq)
            if d > best.get((r, c, dir_name), float('inf')):
                continue
                
            sub_room = rec_grid[r][c]
            
            for (d1, d2), cost in prev_dist[sub_room].items():
                if d1 == dir_name:
                    nxt = (r, c, d2)
                    if d + cost < best.get(nxt, float('inf')):
                        best[nxt] = d + cost
                        heapq.heappush(pq, (d + cost, nxt))
                        
            neighbor = None
            if dir_name == 'N' and r > 0:         neighbor = (r - 1, c, 'S')
            elif dir_name == 'S' and r < m - 1:   neighbor = (r + 1, c, 'N')
            elif dir_name == 'W' and c > 0:       neighbor = (r, c - 1, 'E')
            elif dir_name == 'E' and c < m - 1:   neighbor = (r, c + 1, 'W')
            
            if neighbor and d + 1 < best.get(neighbor, float('inf')):
                best[neighbor] = d + 1
                heapq.heappush(pq, (d + 1, neighbor))
                
        for end_dir, end_node in entry_nodes.items():
            if start_dir != end_dir and end_node in best:
                new_dist[(start_dir, end_dir)] = best[end_node]
                
    return new_dist


# Using `fahh` parsed from day12.txt:
# fahh[room_name] = [recursive_grid, mundane_grid]

# Level 0: Mundane rooms
dist = {room: distances(grids[1]) for room, grids in fahh.items()}

# Check 0 expansions (just deploying T's sub-rooms in mundane mode):
print("0 expansions:", contract_room(fahh['T'][0], dist)[('W', 'E')])  # Example: 40

# Perform 8 recursive expansions
for _ in range(8):
    dist = {room: contract_room(grids[0], dist) for room, grids in fahh.items()}

# Final deployment of T's recursive grid
ans = contract_room(fahh['T'][0], dist)[('W', 'E')]
print("8 expansions:", ans)  # Example: 19472200