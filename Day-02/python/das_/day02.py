commands = open("input.txt").read()
farm = "roygbv"

current = part1 = 0
part2 = len(commands) * 6 - 5

for c in commands:
    nxt = farm.index(c)
    part1 += (nxt - current) % 6 or 6
    current = nxt

# Can technically be removed on full inputs, but including it is more correct
part2 += next((i for i, c in enumerate(farm[1:]) if c in commands), 5)

print("Part 1:", part1)
print("Part 2:", part2)
