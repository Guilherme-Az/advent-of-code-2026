# Day 3 - Foggy Forest

Python solutions for **Advent of Code 2026 — Day 3: Foggy Forest**, which involves counting square patterns formed by trees (`#`) on a 2D grid.

## Project Structure

- `part1.py` — Counts grid-aligned squares.
- `part2.py` — Counts squares at any rotation angle.
- `input.txt` — Puzzle input grid containing trees (`#`) and empty ground (`.`).

## Approach & Algorithm

### Part 1: Grid-Aligned Squares (`part1.py`)

Each grid-aligned square is uniquely identified by its **top-left corner** `(row, column)` and its side length `distance`:

1. Iterate through the grid to find a first tree at `(row, column)`.
2. Search for a second tree on the same row to the right (`column2 > column`), fixing the side length at `distance = column2 - column`.
3. Check whether trees also exist at the two corresponding bottom corners: `(row + distance, column)` and `(row + distance, column2)`.

- **Time Complexity:** $O(R \cdot C^2)$ in the worst case ($O(n^3)$ on an $n \times n$ grid).
- **Space Complexity:** $O(R \cdot C)$ to store the grid.

### Part 2: Rotated Squares (`part2.py`)

In Part 2, squares can be rotated at any angle as long as all four corners land on integer grid coordinates:

1. Fix a canonical starting vertex `(row, column)` (the leftmost vertex, breaking ties by topmost) and pair it with an adjacent vertex `(row2, column2)` where `row2 >= row` and `column2 > column`. This ordering ensures each square is counted exactly once without needing to divide the final count by 4.
2. Compute the edge vector between the two vertices:
   $$\Delta r = \text{row2} - \text{row}, \quad \Delta c = \text{column2} - \text{column}$$
3. Rotate this vector by $90^\circ$ to determine the coordinates of the remaining two corners `(row3, column3)` and `(row4, column4)`.
4. Verify that both calculated points lie within the grid boundaries and contain trees (`#`).

- **Time Complexity:** $O(R^2 \cdot C^2)$ in the worst case ($O(n^4)$ on an $n \times n$ grid), or $O(T^2)$ where $T$ is the number of trees (`#`).
- **Space Complexity:** $O(R \cdot C)$.