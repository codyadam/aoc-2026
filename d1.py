IN = open("in.txt", "r").read().splitlines()

from collections import Counter
from math import prod

ints = [int(i) for i in IN]
N = len(ints)

counter = Counter(ints)

top_3 = [i[0] for i in counter.most_common(3)]
inverted_counter = Counter({i: -n for i, n in counter.items()})
bottom_3 = [i[0] for i in inverted_counter.most_common(3)]

print(prod(top_3))
print(prod(bottom_3))