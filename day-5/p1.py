ranges = []
ids = []

with open("./test.txt", "r") as f:
    in_ids = False
    for line in f:
        line = line.strip()
        if not line:
            in_ids = True
            continue
        if in_ids:
            ids.append(int(line))
        else:
            low, high = line.split("-")
            ranges.append((int(low), int(high)))


def is_fresh(ingredient_id):
    for low, high in ranges:
        if low <= ingredient_id <= high:
            return True
    return False

result = sum(1 for ingredient_id in ids if is_fresh(ingredient_id))

print(result)
