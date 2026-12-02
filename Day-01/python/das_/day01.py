from collections import defaultdict
from functools import reduce

def solve(values, part):
    numbers = defaultdict(int)
    for x in values:
        numbers[x] += 1
    numbers = sorted(numbers.items(), key=lambda v: v[1], reverse=part%2)
    return reduce(lambda a, b: (a * b), (numbers[i][0] for i in range(3)), 1)

values = list(map(int, open("input.txt").readlines()))
print("Part 1:", solve(values, 1))
print("Part 2:", solve(values, 2))
