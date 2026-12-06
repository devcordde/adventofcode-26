package fyi.pauli.aoc.days

import fyi.pauli.aoc.day
import kotlin.math.roundToInt
import kotlin.math.sqrt

private typealias Point = Pair<Int, Int>

private val ANCHORS = mapOf(1 to (47 to 30), 2 to (29 to 59), 3 to (56 to 35))

private fun Map<Int, Set<Int>>.distancesFrom(start: Int): Map<Int, Int> =
    generateSequence(setOf(start) to mapOf(start to 0)) { (frontier, dist) ->
        val level = dist.getValue(frontier.first()) + 1
        frontier
            .flatMap(::getValue)
            .filterNot(dist::containsKey)
            .toSet()
            .takeIf { it.isNotEmpty() }
            ?.let { next -> next to dist + next.associateWith { level } }
    }.last().second

private fun squaredDistance(a: Point, b: Point) =
    (a.first - b.first) * (a.first - b.first) + (a.second - b.second) * (a.second - b.second)

private val orientations: List<(Point) -> Point> =
    listOf<(Point) -> Point>({ it }, { (x, y) -> y to x }).flatMap { swap ->
        listOf(1 to 1, 1 to -1, -1 to 1, -1 to -1).map { (sx, sy) ->
            { p: Point -> swap(p).let { (x, y) -> sx * x to sy * y } }
        }
    }

val day6 = day(6) {
    val graph by lazy {
        inputLines
            .flatMap { line ->
                val (from, tos) = line.split("-").let { (a, b) -> a.toInt() to b.split(",").map(String::toInt) }
                tos.flatMap { to -> listOf(from to to, to to from) }
            }
            .groupBy({ it.first }, { it.second })
            .mapValues { it.value.toSet() }
    }

    first = {
        val border = graph.filterValues { it.size < 4 }.keys

        generateSequence(border to border) { (frontier, seen) ->
            frontier
                .flatMap(graph::getValue)
                .filterNot(seen::contains)
                .toSet()
                .takeIf { it.isNotEmpty() }
                ?.let { it to seen + it }
        }
            .last()
            .first
            .single()
    }

    second = {
        val corners = graph.filterValues { it.size == 2 }.keys
        val fromA = graph.distancesFrom(corners.first())
        val side = corners.drop(1).minOf(fromA::getValue)
        val fromB = graph.distancesFrom(corners.first { fromA[it] == side })

        fun local(id: Int): Point = fromA.getValue(id).let { a ->
            fromB.getValue(id).let { b -> (a - b + side) / 2 to (a + b - side) / 2 }
        }

        val scale = sqrt(squaredDistance(ANCHORS.getValue(1), ANCHORS.getValue(2)).toDouble() /
                squaredDistance(local(1), local(2))).roundToInt()

        orientations
            .map { rotate ->
                { id: Int ->
                    rotate(local(id).first - local(1).first to local(id).second - local(1).second)
                        .let { (dx, dy) -> ANCHORS.getValue(1).let { (ax, ay) -> ax + scale * dx to ay + scale * dy } }
                }
            }
            .single { place -> ANCHORS.all { (id, target) -> place(id) == target } }(2026)
            .let { (x, y) -> "$x,$y" }
    }
}
