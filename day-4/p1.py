with open("./test.txt", "r") as f:
    grid = [line.rstrip("\n") for line in f if line.strip()]

result = 0
for r, row in enumerate(grid):
    for c, ch in enumerate(row):
        if ch != "@":
            continue
        adjacent = 0
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if dr == 0 and dc == 0:
                    continue
                nr, nc = r + dr, c + dc
                if 0 <= nr < len(grid) and 0 <= nc < len(grid[nr]) and grid[nr][nc] == "@":
                    adjacent += 1
        if adjacent < 4:
            result += 1

print(result)
