# Day 1 - Dusty Shed

Python solutions for Day 1 that read integers from `input.txt` and compute the product of three target numbers based on their frequency.

## Part 1 (`part1.py`)

Finds the product of three high-frequency numbers while streaming the input:

- Counts occurrences of each integer in `input.txt` using a `counter` dictionary (`number -> count`).
- Maintains `most_used_nums` sorted in ascending order of frequency (`key=counter.get`), keeping the lowest-frequency element of the current selection at `most_used_nums[0]`.
- Skips `current_number` if it is already in `most_used_nums`, fills up to 3 elements, and replaces `most_used_nums[0]` only when `counter.get(current_number) > counter.get(most_used_nums[0])`.
- Outputs the product `most_used_nums[0] * most_used_nums[1] * most_used_nums[2]`.

## Part 2 (`part2.py`)

Groups numbers by frequency to efficiently pull from the lowest frequency buckets:

- Tracks both `counter` (`number -> frequency`) and `numbers_by_frequency` (`frequency -> list of numbers with that frequency`).
- When an existing number's frequency increases, moves it from `numbers_by_frequency[number_frequency - 1]` to `numbers_by_frequency[number_frequency]` and removes empty frequency buckets using `.pop(...)`.
- Collects numbers starting from `min(numbers_by_frequency)` into `least_used_number` and outputs the product of the first three (`least_used_number[0] * least_used_number[1] * least_used_number[2]`).

## Notes & Takeaways

- Processing `input.txt` in a single pass runs in $O(N)$ over the input lines without needing to re-sort the full dataset on every step.
- Separating frequency tracking (`counter`) from frequency bucketing (`numbers_by_frequency`) makes Part 2 cleaner for querying the least frequent values.
