def getRightCornerCandidateOffsets(x, y, forest, max_y):
    out = []
    for search_y in range(y, max_y):
        for search_x, tree in forest[search_y].items():
            if search_x > x:
                out.append((search_x - x, search_y - y))

    return out


def treeAtBottomCorner(x, y, right_x_offset, right_y_offset, forest):
    bottom_corner_x = x - right_y_offset
    bottom_corner_y = y + right_x_offset
    try:
        return bottom_corner_x in forest[bottom_corner_y]
    except:
        return False


def treeAtDiagonalCorner(x, y, right_x_offset, right_y_offset, forest):
    diagonal_corner_x = x + right_x_offset - right_y_offset
    diagonal_corner_y = y + right_x_offset + right_y_offset
    try:
        return diagonal_corner_x in forest[diagonal_corner_y]
    except:
        return False


forest = []
max_y = 0
with open("input.txt", "r") as f:
    for line in f:
        max_y += 1
        forest.append(
            {idx: True for idx, char in enumerate(line.strip()) if char == "#"}
        )

total_squares = 0

for y, row in enumerate(forest):
    for x, _ in row.items():
        right_corner_candidate_offsets = getRightCornerCandidateOffsets(
            x, y, forest, max_y
        )

        for candidate_x_offset, candidate_y_offset in right_corner_candidate_offsets:
            tree_at_bottom_corner = treeAtBottomCorner(
                x, y, candidate_x_offset, candidate_y_offset, forest
            )

            tree_at_diagonal_corner = treeAtDiagonalCorner(
                x, y, candidate_x_offset, candidate_y_offset, forest
            )

            if tree_at_bottom_corner and tree_at_diagonal_corner:
                total_squares += 1

print(total_squares)
