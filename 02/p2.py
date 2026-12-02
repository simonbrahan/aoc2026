from collections import Counter

with open("input.txt", "r") as f:
    path_counts = Counter(f.read().strip())

waypoints = ["r","v","b","g","y","o"]

total_distance = 1
next_jump = 5
for waypoint in waypoints:
    if path_counts[waypoint] == 0:
        next_jump -= 1
        continue

    total_distance += next_jump + (path_counts[waypoint] - 1) * 6
    next_jump = 5

print(total_distance)
