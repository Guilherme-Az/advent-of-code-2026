# Pass Password Word

Solutions for the **Day 8** puzzle of **Advent of Code**. The password is read from a string built by repeatedly extending a seed; Part 1 simulates the extension directly, while Part 2 never builds the string and instead maps each requested position back to the seed through its triangular-number step structure.

## Structure

| File | Description |
|---|---|
| `part1.py` | Builds the extended string step by step until it contains the password, then slices it out. |
| `part2.py` | Adds the `100000000000000` offset to the start, then maps each password index back to its source position (via `isqrt`) until it lands inside the seed. |
| `input.txt` | Puzzle input: seed, password start and password length. |

## Input Format

```
Seed: abcde
Password start: 60
Password length: 8
```

## How It Works

### Part 1: Direct Simulation

1. Parses the three input lines (seed, start, length) and computes the minimum string length needed: `start + length - 1`.
2. On each step `N` (from 1), takes the `N` letters starting at the `N`-th position, reverses them and appends them to the string.
3. Stops once the string is long enough and prints the slice `[start - 1 : start + length - 1]`.

### Part 2: Index Mapping

1. Adds `PASSWORD_START_OFFSET = 100000000000000` to the password start. Building a string of that size is impossible, so the string is never constructed.
2. With seed length $L_0$, the length after step $N$ is $S_N = L_0 + N(N+1)/2$. An index `idx` ($\ge L_0$) was created on step $N$ when $S_{N-1} \le idx < S_N$; `getFinalStep` finds $N$ using `math.isqrt` (integers only, no float precision issues) plus a rounding correction.
3. With $k = idx - S_{N-1}$, the letter is a copy of position $2N - 2 - k$ (`getLastIndex`), since step $N$ copies positions $N-1 \dots 2N-2$ in reverse order.
4. Repeats until the index falls inside the seed, then reads the letter from it. The index shrinks fast ($\sim 10^{14} \to 10^7 \to 10^4 \to \dots$), so each letter needs only a few iterations.

## Example

Seed `abcde`, start `60`, length `8`:

| Part | Result |
|---|---|
| 1 | `dceacbed` |
| 2 | `edebcaac` |

Setting `PASSWORD_START_OFFSET = 0` in `part2.py` should reproduce the Part 1 result (`dceacbed`).

## Complexity

Part 1 grows quadratically with the number of steps (step $N$ adds $N$ letters), so it is only practical for positions up to about $10^5$. Part 2 is $O(\text{password\_length} \cdot \log\log(\text{start}))$ in practice, since each letter needs only a handful of index mappings.