import operator
from functools import reduce
from itertools import combinations

with open("../day08.txt") as f:
    boxes = [tuple(int(v) for v in line.split(",")) for line in f]


def distance(points) -> int:
    a, b = points
    return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2


box_circuits = {item: {item} for item in boxes}
box_count = len(boxes)

for i, (a, b) in enumerate(sorted(combinations(boxes, 2), key=distance)):
    box_circuits[a].update(box_circuits[b])

    if len(box_circuits[a]) == box_count:
        print(a[0] * b[0])
        break

    for box in box_circuits[b]:
        box_circuits[box] = box_circuits[a]

    if i == 999:
        circuits = sorted(
            {frozenset(circuit) for circuit in box_circuits.values()},
            key=len,
            reverse=True,
        )
        print(reduce(operator.mul, map(len, circuits[:3]), 1))
