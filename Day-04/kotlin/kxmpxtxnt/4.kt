package fyi.pauli.aoc.days

import fyi.pauli.aoc.day

private fun String.minPeriod() =
    (1..length).first { period ->
        (0 until period).all { start ->
            slice(start until length step period)
                .filter { it != '?' }
                .toSet().size <= 1
        }
    }

val day4 = day(4) {
    first = {
        inputLines.sumOf(String::minPeriod)
    }

    second = {
        inputLines.joinToString("").minPeriod()
    }
}
