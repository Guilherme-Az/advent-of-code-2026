# Day 2 - Waypoint Robot

Python solution for **Day 2** of **Advent of Code 2026**, where a robot travels along a repeating cycle of six colored waypoints (`r`, `o`, `y`, `g`, `b`, `v`) starting at `r`.

## Problem Summary

Waypoints repeat in the cycle `r` (1) -> `o` (2) -> `y` (3) -> `g` (4) -> `b` (5) -> `v` (6), always moving forward to the next matching color:

* If `color_values[destination] > color_values[origin]`: `color_values[destination] - color_values[origin]`
* Otherwise: `6 - color_values[origin] + color_values[destination]`

### Part 1

Follows each instruction in the program sequentially from `origin = "r"`, accumulating the forward distance traveled at each step.

**Complexity Analysis:**
* Time Complexity: `O(N)` — processes each instruction exactly once.
* Auxiliary Space Complexity: `O(1)` — uses a fixed-size color mapping and a constant number of variables.

### Part 2

Rearranges the available instructions dynamically so that, at each step, the robot picks the remaining color that yields the greatest forward distance from `origin`, consumes one instance of that color (`colors_left`), and updates `origin = destination`.

**Complexity Analysis:**
* Time Complexity: `O(N)` — counts the available colors in `O(N)`, then processes all `N` instructions. Each iteration examines at most six colors, so each selection takes `O(1)`.
* Auxiliary Space Complexity: `O(1)` — stores frequencies and distances for at most six distinct colors.

Here, `N` represents the number of instructions. Space complexity excludes the input string itself, which requires `O(N)` memory.

## Folder Structure

* `part1.py` — reads the program string and sums the distance of each instruction in order.
* `part2.py` — tracks remaining counts per color (`colors_left`), greedily selects the furthest color each step, and removes exhausted colors with `.pop(...)`.
* `input.txt` — sample and puzzle inputs.
