input = strip(read(joinpath(@__DIR__, "Day-02.txt"), String))

function part1(input)
    positions = Dict(c => i for (i, c) in enumerate("roygbv"))
    total = 0
    curr = 'r'
    for char in input
        total += mod1(positions[char] - positions[curr], 6)
        curr = char
    end
    return total
end

println("Part 1: ", part1(input), "\nPart 2: ", length(input) * 6 - 5)
