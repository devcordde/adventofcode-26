import functools
import re

@functools.cache
def trivial(state: int, command: str) -> int:
    if match := re.search(r'\[(\d)\]', command):
        result = int(f"{state}{match.group(1)}")
    elif match := re.search(r'\[\*(\d)\]', command):
        result = state * int(match.group(1))
    elif match := re.search(r'\[/(\d)\]', command):
        result = state // int(match.group(1))
    elif match := re.search(r'\[(\d)->(\d)\]', command):
        result = int(str(state).replace(match.group(1), match.group(2)))
    elif command == "[oct]":
        result = int(oct(state)[2:])
    elif command == "[bksp]":
        result = state // 10

    return result if result < 10000 else state

def solve(commands: [str], part: int) -> int:
    possible = {0}
    iteration = 0
    while True:
        new_possible = possible.union({trivial(k, command) for k in possible for command in commands})
        if part % 2 and (iteration := iteration + 1) > 3 or len(new_possible) == len(possible):
            break
        possible = new_possible
    return sum(possible)

commands = open("input.txt").read().split(" ")
print("Part 1:", solve(commands, 1))
print("Part 2:", solve(commands, 2))
