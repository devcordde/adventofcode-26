package fyi.pauli.aoc.days;

import fyi.pauli.aoc.day

val day1 = day(1) {
    val sorted = inputLines.groupingBy(String::toInt).eachCount().entries.sortedBy { it.value }.map { it.key }

    first = {
        sorted.takeLast(3).reduce(Int::times)
    }

    second = {
        sorted.take(3).reduce(Int::times)
    }
}