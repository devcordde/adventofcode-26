input = parse.(Int, readlines(joinpath(@__DIR__, "Day-01.txt")))
counts = Dict{Int, Int}()
for n in input
    counts[n] = get(counts, n, 0) + 1
end
entries = collect(counts)
println("Part 1: ", prod(first, partialsort(entries, 1:3, by=last, rev=true)))
println("Part 1: ", prod(first, partialsort(entries, 1:3, by=last)))
