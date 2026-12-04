def distanceToTreesOnRight(row, x):
    return [i - x for i in range(x + 1, len(row)) if row[i]]


def treeAtBottomCorner(x, y, dist):
    try:
        return forest[y + dist][x]
    except:
        return False


def treeAtDiagonalCorner(x, y, dist):
    try:
        return forest[y + dist][x + dist]
    except:
        return False


forest = []
with open("input.txt", "r") as f:
    for line in f:
        forest.append([char == "#" for char in line.strip()])

total_squares = 0

for y, row in enumerate(forest):
    for x, is_tree in enumerate(row):
        if not is_tree:
            continue

        for dist in distanceToTreesOnRight(row, x):
            if treeAtBottomCorner(x, y, dist) and treeAtDiagonalCorner(x, y, dist):
                total_squares += 1

print(total_squares)
