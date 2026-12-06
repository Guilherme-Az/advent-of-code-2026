# Day 6: Obscured Airfield

Solutions for **Day 6** of **Advent of Code 2026**. The input is modeled as a square grid graph; node positions are reconstructed through local triangulation and edge pruning, then aligned with the target reference frame using the dihedral group $D_4$ symmetries and a translation.

## Structure

| File | Description |
|---|---|
| `part1.py` | Finds the center node of the grid by walking the boundary and interior via common neighbors, cutting edges as they are used. |
| `part2.py` | Reconstructs relative 2D coordinates, aligns them to the target frame using anchor nodes `1`, `2` and `3` (trying all 8 $D_4$ transformations plus a translation), and prints the coordinates of node `2026`. |
| `input.txt` | Puzzle input: the graph's edge list. |

## How It Works

### Part 1: Finding the Grid Center

1. Parses the edge list into an undirected adjacency structure and computes the grid side length with `math.isqrt(len(connections))`.
2. Starts from a corner node (degree `2`), removes its initial boundary edges (`cut`), and uses common neighbors (`common_neighbour`) to step row by row and column by column toward `(square_side // 2, square_side // 2)`.
3. Prints the ID of the center node.

### Part 2: Locating Node `2026`

1. **Relative reconstruction:** starting from a corner at `(0, 0)`, propagates `(row, col)` coordinates column by column using common neighbors and edge removals, until the anchor nodes (`1`, `2`, `3`) and the target (`2026`) are placed.
2. **Alignment:** tries the 8 reflections/rotations in `TRANSFORMS`, each combined with the translation `(dx, dy)` that maps node `1` to `(47, 30)`. Only transforms that simultaneously place node `2` at `(29, 59)` and node `3` at `(56, 35)` are accepted.
3. **Result:** prints the `x,y` coordinates of node `2026` in the target frame.

## Complexity

Reconstruction is $O(N)$ in the number of nodes, and the alignment step tests a constant 8 transformations.