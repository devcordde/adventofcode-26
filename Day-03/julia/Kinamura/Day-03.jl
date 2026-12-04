input = readlines(joinpath(@__DIR__, "Day-03.txt"))

function count_squares(corners, rotated=false)
    total = 0
    for a in corners, b in corners
        dist_row, dist_column = Tuple(b - a)
        (rotated ? dist_row >= 0 : dist_row == 0) && dist_column > 0 || continue
        offset = CartesianIndex(dist_column, -dist_row)
        if a + offset in corners && b + offset in corners
            total += 1
        end
    end
    return total
end

corners = Set(
    CartesianIndex(row, column)
    for (row, line) in enumerate(input)
    for (column, char) in enumerate(line)
    if char == '#'
)

println("Part 1: ", count_squares(corners))
println("Part 2: ", count_squares(corners, true))
