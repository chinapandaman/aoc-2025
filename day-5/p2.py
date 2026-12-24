ranges = []

with open("./test.txt", "r") as f:
    for line in f:
        line = line.strip()
        if not line:
            break
        low, high = line.split("-")
        ranges.append((int(low), int(high)))

# Sort by start, then merge overlapping ranges
ranges.sort()
merged = []
for low, high in ranges:
    if merged and low <= merged[-1][1] + 1:
        merged[-1] = (merged[-1][0], max(merged[-1][1], high))
    else:
        merged.append((low, high))

result = sum(high - low + 1 for low, high in merged)

print(result)
