package fyi.pauli.aoc.days

import fyi.pauli.aoc.day

private fun press(button: String, value: Long): Long = when {
    button == "oct" -> value.toString(8).toLong()
    button == "bksp" -> value / 10
    button.startsWith("*") -> value * button.drop(1).toLong()
    button.startsWith("/") -> value / button.drop(1).toLong()
    "->" in button -> button.split("->").let { (from, to) -> value.toString().replace(from, to).toLong() }
    else -> "$value$button".toLong()
}

val day5 = day(5) {
    val buttons by lazy { Regex("""\[(.*?)]""").findAll(input).map { it.groupValues[1] }.toList() }

    first = {
        generateSequence(setOf(0L)) { values ->
            values.flatMap { value -> buttons.map { press(it, value) } }.toSet()
        }
            .take(4)
            .flatten()
            .toSet()
            .sum()
    }

    second = {
        generateSequence(setOf(0L) to setOf(0L)) { (frontier, seen) ->
            frontier
                .flatMap { value -> buttons.map { press(it, value).takeIf { i -> i <= 9999 } ?: value } }
                .filterNot(seen::contains)
                .toSet()
                .takeIf { it.isNotEmpty() }
                ?.let { it to seen + it }
        }
            .last()
            .second
            .sum()
    }
}
