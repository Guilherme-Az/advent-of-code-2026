# Day 2 — Waypoint Robot

Python solution for **Day 2** of **Advent of Code 2026**, where a robot travels along a repeating cycle of six colored waypoints (`r`, `o`, `y`, `g`, `b`, `v`) starting at `r`.

## Problem Summary

Waypoints repeat in the cycle `r` (1) -> `o` (2) -> `y` (3) -> `g` (4) -> `b` (5) -> `v` (6), always moving forward to the next matching color:

* If `color_values[destination] > color_values[origin]`: `color_values[destination] - color_values[origin]`
* Otherwise: `6 - color_values[origin] + color_values[destination]`

### Part 1
Follows each instruction in the program sequentially from `origin = "r"`, accumulating the forward distance traveled at each step.

### Part 2
Rearranges the available instructions dynamically so that, at each step, the robot picks the remaining color that yields the greatest forward distance from `origin`, consumes one instance of that color (`colors_left`), and updates `origin = destination`.

## Folder Structure

* `part1.py` — reads the program string and sums the distance of each instruction in order.
* `part2.py` — tracks remaining counts per color (`colors_left`), greedily selects the furthest color each step, and removes exhausted colors with `.pop(...)`.
* `input.txt` — sample and puzzle inputs.