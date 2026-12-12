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


# Part 1
# while len(contents) > 1:
#     corner = []
#     edges = []

#     for key in contents:
#         if contents[key] is not None:
#             if len(contents[key]) == 2:
#                 corner.append(key)
#             elif len(contents[key]) == 3:
#                 edges.append(key)

#     for light in corner:
#         for item in contents:
#             if contents[item] is not None:
#                 contents[item].discard(light)
#         contents.pop(light)

#     for light in edges:
#         for item in contents:
#             if contents[item] is not None:
#                 contents[item].discard(light)
#         contents.pop(light)

    

# print(contents)

# Part 2


from collections import defaultdict, deque

adj = defaultdict(set)
with open("day6.txt", "r", encoding="utf-8") as f:
    for line in f.read().splitlines():
        if not line.strip():
            continue
        node, neighbors = line.split("-")
        u = int(node)
        for v_str in neighbors.split(","):
            v = int(v_str)
            adj[u].add(v)
            adj[v].add(u)

coords = {1: (0, 0)}
n1 = list(adj[1])
coords[n1[0]] = (1, 0)

perp_dirs = [(0, 1), (0, -1)]
perp_idx = 0
for other in n1[1:]:
    if len(adj[n1[0]] & adj[other]) == 1:
        coords[other] = (-1, 0)
    else:
        coords[other] = perp_dirs[perp_idx]
        perp_idx += 1

total_nodes = len(adj)
while len(coords) < total_nodes:
    progress = False
    for u in list(coords.keys()):
        ux, uy = coords[u]
        placed_neighbors = [v for v in adj[u] if v in coords]
        unplaced_neighbors = [v for v in adj[u] if v not in coords]
        
        if not unplaced_neighbors:
            continue

        for w in unplaced_neighbors:
            opp = [ref for ref in placed_neighbors if len(adj[ref] & adj[w]) == 1]
            if opp:
                rx, ry = coords[opp[0]]
                coords[w] = (2 * ux - rx, 2 * uy - ry)
                placed_neighbors.append(w)
                progress = True
                continue

            for ref in placed_neighbors:
                common = (adj[ref] & adj[w]) - {u}
                if common:
                    diag = next(iter(common))
                    if diag in coords:
                        rx, ry = coords[ref]
                        dx_coord, dy_coord = coords[diag]
                        wx = ux + (dx_coord - ux) - (rx - ux)
                        wy = uy + (dy_coord - uy) - (ry - uy)
                        coords[w] = (wx, wy)
                        placed_neighbors.append(w)
                        progress = True
                        break
    if not progress:
        print("Stuck! Placed:", len(coords), "of", total_nodes)
        break

def transform(x, y, mode):
    symmetries = [
        (x, y), (-x, y), (x, -y), (-x, -y),
        (y, x), (-y, x), (y, -x), (-y, -x),
    ]
    return symmetries[mode]

target_1 = (47, 30)
target_2 = (29, 59)
target_3 = (56, 35)

r1, r2, r3, r2026 = coords[1], coords[2], coords[3], coords[2026]

found = False
for mode in range(8):
    t1 = transform(*r1, mode)
    t2 = transform(*r2, mode)
    t3 = transform(*r3, mode)

    dx = target_1[0] - t1[0]
    dy = target_1[1] - t1[1]

    if (t2[0] + dx, t2[1] + dy) == target_2 and (t3[0] + dx, t3[1] + dy) == target_3:
        t2026 = transform(*r2026, mode)
        print(f"{t2026[0] + dx},{t2026[1] + dy}")
        found = True
