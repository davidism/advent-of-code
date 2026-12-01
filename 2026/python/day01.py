import operator
from collections import Counter
from functools import reduce

with open("../day01.txt") as f:
    data = Counter(int(line) for line in f)

print(reduce(operator.mul, (n[0] for n in data.most_common(3)), 1))
print(reduce(operator.mul, (n[0] for n in data.most_common()[-3:]), 1))
