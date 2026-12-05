lines = ARGF.read.lines.map(&:chomp).map { Integer(it) }

occurrences = lines.tally

def solve(occurrences, direction)
  occurrences.sort_by { |k, v| v * direction }.take(3).map { |k, v| k }.reduce(:*)
end

puts "Part 1: #{solve(occurrences, -1)}"
puts "Part 2: #{solve(occurrences, 1)}"
