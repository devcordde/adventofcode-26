WAYPOINTS = %w[r o y g b v r o y g b v]

instructions = ARGF.read.chomp.split('')

def distance(current_position, instruction)
  current_index = WAYPOINTS.index(current_position)
  new_index = WAYPOINTS.drop(current_index + 1).index(instruction) + current_index + 1

  new_index - current_index
end

def part1(instructions)
  distance = 0
  current_position = 'r'

  instructions.each do |instruction|
    distance += distance(current_position, instruction)
    current_position = instruction
  end

  distance
end

def part2(instr)
  instructions = instr.dup

  current_position = 'r'
  distance = 0

  instructions.length.times do
    next_best_instruction = instructions.sort_by { distance(current_position, it) }.last

    distance += distance(current_position, next_best_instruction)
    current_position = next_best_instruction
    instructions.delete_at(instructions.index(next_best_instruction))
  end

  distance
end

puts "Part 1: #{part1(instructions)}"
puts "Part 2: #{part2(instructions)}"
