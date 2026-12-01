from collections import Counter
from functools import reduce

with open("input.txt", "r") as f:
    c = Counter(int(line.strip()) for line in f)

print(reduce(lambda acc, item: acc * item[0], c.most_common()[-3:], 1))
