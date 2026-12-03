s = open("input.txt").read().split("\n")
max_len = len(s)
coords = {(i, j) for i in range(max_len) for j in range(max_len) if s[i][j] == "#"}
sum1, sum2 = 0, 0

for (i, j) in coords:
    for k in range(1, min(max_len - i, max_len - j)):
        sum1 += ((i + k, j) in coords) and ((i, j + k) in coords) and ((i + k, j + k) in coords)
        for l in range(1, max_len - k):
            sum2 += ((i + l, j + k) in coords) and ((i + k + l, j + k - l) in coords) and ((i + k, j - l) in coords)

print("Part 1:", sum1)
print("Part 2:", sum1 + sum2)
