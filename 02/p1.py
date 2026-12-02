waypoint_distances = {}
waypoints = ["r", "o", "y", "g", "b", "v"]
for i in range(6):
    waypoint_distances[waypoints[i]] = dict(
        zip(waypoints[i + 1 :] + waypoints[: i + 1], range(1, 7))
    )

with open("input.txt", "r") as f:
    path = list(f.read().strip())

current_waypoint = "r"
total_distance = 0

for next_waypoint in path:
    total_distance += waypoint_distances[current_waypoint][next_waypoint]
    current_waypoint = next_waypoint

print(total_distance)
