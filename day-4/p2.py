def count_adjacent(grid, r, c):
    adjacent = 0
    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):
            if dr == 0 and dc == 0:
                continue
            nr, nc = r + dr, c + dc
            if 0 <= nr < len(grid) and 0 <= nc < len(grid[nr]) and grid[nr][nc] == "@":
                adjacent += 1
    return adjacent


with open("./test.txt", "r") as f:
    grid = [list(line.rstrip("\n")) for line in f if line.strip()]

result = 0
while True:
    removable = [
        (r, c)
        for r, row in enumerate(grid)
        for c, ch in enumerate(row)
        if ch == "@" and count_adjacent(grid, r, c) < 4
    ]
    if not removable:
        break
    for r, c in removable:
        grid[r][c] = "."
        result += 1

print(result)
