import math

lines: list[str] = open("input.txt").read().split("\n")
seed = lines[0].split(" ")[1]
start = int(lines[1].split(" ")[2])
length = int(lines[2].split(" ")[2])

def get_index(index):
    if index <= len(seed):
        return seed[index - 1]

    index -= len(seed)
    n = math.ceil(-0.5 + math.sqrt(1 + 8 * index) / 2)
    offset = n * (n + 1) // 2 - index
    index = n + offset
    return get_index(index)


print("Part 1:", "".join([get_index(start + a) for a in range(length)]))
print("Part 2:", "".join([get_index(start + a + 100000000000000) for a in range(length)]))
