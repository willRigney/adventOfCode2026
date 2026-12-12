with open("day3.txt") as f:
    grid = [line.strip() for line in f if line.strip()]

row = len(grid)
length = len(grid[0])

tally = 0


for r in range(row):
    for c in range(length):
        if grid[r][c] != "#":
            pass
        else:
            for dr in range(row - r):
                for dc in range(1, length - c):
                    r2, c2 = r + dr, c + dc
                    r3, c3 = r + dr + dc, c + dc - dr
                    r4, c4 = r + dc, c - dr
        
                    if (0 <= r2 < row and 0 <= c2 < length and
                        0 <= r3 < row and 0 <= c3 < length and
                        0 <= r4 < row and 0 <= c4 < length):
                        if grid[r2][c2] == "#" and grid[r3][c3] == "#" and grid[r4][c4] == "#":
                            tally += 1
print(tally)