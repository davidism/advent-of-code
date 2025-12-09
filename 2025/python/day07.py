with open("../day07.txt") as f:
    start = next(f).index("S")
    splitters = {
        (x, y) for y, line in enumerate(f, 1) for x, c in enumerate(line) if c == "^"
    }

beams = {start: 1}
splits = set()

for y in range(2, max(splitters, key=lambda v: v[1])[1] + 1, 2):
    next_beams = {}

    for x, count in beams.items():
        if (x, y) in splitters:
            splits.add((x, y))
            next_beams[x - 1] = next_beams.get(x - 1, 0) + count
            next_beams[x + 1] = next_beams.get(x + 1, 0) + count
        else:
            next_beams[x] = next_beams.get(x, 0) + count

    beams = next_beams

print(len(splits))
print(sum(beams.values()))
