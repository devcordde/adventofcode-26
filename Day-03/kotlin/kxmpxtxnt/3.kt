package fyi.pauli.aoc.days

import fyi.pauli.aoc.day

private fun List<String>.isTree(row: Int, col: Int) = getOrNull(row)?.getOrNull(col) == '#'

val day3 = day(3) {
    first = {
        val grid = inputLines
        grid.indices.sumOf { row ->
            grid[row].indices
                .filter { grid.isTree(row, it) }
                .let { cols ->
                    cols.withIndex().sumOf { (i, left) ->
                        cols.drop(i + 1).count { right ->
                            val below = row + right - left
                            grid.isTree(below, left) && grid.isTree(below, right)
                        }
                    }
                }
        }
    }

    second = {
        val trees = inputLines.flatMapIndexed { row, line ->
            line.indices.filter { line[it] == '#' }.map { row to it }
        }

        trees.sumOf { (row, col) ->
            trees.count { (r, c) ->
                val dRow = r - row
                val dCol = c - col
                dCol > 0 && dRow >= 0
                    && inputLines.isTree(row + dCol, col - dRow)
                    && inputLines.isTree(r + dCol, c - dRow)
            }
        }
    }
}
