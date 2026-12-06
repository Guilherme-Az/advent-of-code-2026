# Day 4: Perilous Pier

Python solutions for Day 4 of Advent of Code 2025.

The challenge consists of repairing damaged shipping container barcodes. Each barcode is a sequence of colors (`r`, `o`, `y`, `g`, `b`, `v`), where `?` represents an unknown color.

A barcode printer repeats a given sequence of instructions until the desired barcode length is reached. The goal is to find the shortest possible instruction sequence that matches all known positions.

## Part 1

- Processes each barcode independently.
- Collects known positions and distinct colors.
- Uses the number of distinct colors as the initial minimum sequence length.
- Checks whether known colors assigned to the same position in the repeating sequence are consistent.
- Increases the sequence length until a valid solution is found.
- Sums the minimum instruction counts across all barcodes.

Let `B` be the number of barcodes, `N` the maximum length of a barcode, and `K` the maximum number of known positions in a barcode.

- **Time Complexity:** O(B * K * N), with a worst-case upper bound of O(B * N²).
- **Space Complexity:** O(N).

## Part 2

- Removes all newlines by concatenating the input into a single barcode.
- Applies the same approach as Part 1 to find the shortest valid instruction sequence.

Let `N` be the total length of the concatenated barcode and `K` its number of known positions.

- **Time Complexity:** O(K * N), with a worst-case upper bound of O(N²).
- **Space Complexity:** O(N).
