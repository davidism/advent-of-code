waypoint_index = {k: i for i, k in enumerate("roygbv")}

with open("../day02.txt") as f:
    original = [waypoint_index[c] for c in f.read().strip()]

# roygbv
# 012345


def run(program: list[int]) -> int:
    current = 0
    distance = 0

    for waypoint in program:
        if waypoint == current:
            distance += 6
        elif waypoint > current:
            distance += waypoint - current
        else:
            distance += 6 - current + waypoint

        current = waypoint

    return distance


print(run(original))
longest = sorted(original, key=lambda x: 6 if x == 0 else x, reverse=True)
print(run(longest))
