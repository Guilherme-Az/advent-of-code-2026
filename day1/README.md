# Day 1

Python solutions for Day 1, reading integers from `input.txt` and computing the product of three target numbers based on frequency.

## Part 1 (`part1.py`)

- Counts occurrences of each integer in `input.txt` using a `counter` dictionary (`number -> count`).
- Maintains `most_used_nums` sorted in ascending order of frequency (`key=counter.get`), so `most_used_nums[0]` always holds the lowest-frequency element currently in the top 3.
- Avoids duplicates when `current_number` is already in `most_used_nums`, fills up to 3 elements, and replaces `most_used_nums[0]` only when `counter.get(current_number) > counter.get(most_used_nums[0])`.
- Prints the product of the three selected numbers (`most_used_nums[0] * most_used_nums[1] * most_used_nums[2]`).

## Part 2 (`part2.py`)

- Tracks both `counter` (`number -> frequency`) and `numbers_by_frequency` (`frequency -> list of numbers with that frequency`).
- Whenever an existing number increments its frequency, it is moved from `numbers_by_frequency[number_frequency - 1]` to `numbers_by_frequency[number_frequency]`, cleaning up empty frequency buckets via `.pop(...)`.
- Extracts numbers from the lowest frequencies using `min(numbers_by_frequency)` into `least_used_number` and prints the product of the first three (`least_used_number[0] * least_used_number[1] * least_used_number[2]`).

## Notes & Takeaways

- Streaming line-by-line runs in $O(N)$ over the input lines without re-sorting all numbers on every iteration.
- Future edge-case hardening: skipping blank lines before `int(...)` and handling inputs with fewer than 3 distinct numbers safely.
```[cite: 5, 6]

<FollowUp label="Queres que atualize também o README.md principal com o link para o Dia 1?" query="Atualiza o README.md principal do repositório em inglês para marcar o Dia 1 concluído e apontar para day-01/README.md."/>