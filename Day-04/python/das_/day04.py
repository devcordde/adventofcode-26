def solve(codes):
    sum = 0
    for code in codes:
        for i in range(1, len(code) + 1):
            subs = [code[k:min(i + k, len(code))] for k in range(0, len(code), i)]
            if all(len({seq[j] for seq in subs if len(seq) > j and seq[j] != "?"}) <= 1 for j in range(len(subs[0]))):
                sum += i
                break
    return sum

lines = open("input.txt").read().split("\n")
print("Part 1:", solve(lines))
print("Part 2:", solve(["".join(lines)]))
