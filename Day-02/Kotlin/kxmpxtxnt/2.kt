package fyi.pauli.aoc.days

import fyi.pauli.aoc.day

private const val ORDER = "roygbv"

private fun distance(from: Char, to: Char): Int =
    (ORDER.indexOf(to) - ORDER.indexOf(from) - 1).mod(6) + 1

val day2 = day(2) {
    first = {
        "r$input"
            .zipWithNext(::distance)
            .sum()
    }

    second = {
        val left = ORDER.map { c ->
            input.count { it == c }
        }.toMutableList()

        generateSequence('r') { cur ->
            val i = ORDER.indexOf(cur)
            (0..5).map { (i - it).mod(6) }
                .firstOrNull { left[it] > 0 }
                ?.also { left[it]-- }
                ?.let { ORDER[it] }
        }.zipWithNext(::distance).sum()
    }
}