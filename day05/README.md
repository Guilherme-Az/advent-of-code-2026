# Day 5: Fancy Microwave

Java solution for the fancy microwave puzzle. The screen starts at `0`, and the puzzle input is a list of buttons:

| Button   | Effect                                                         |
|----------|----------------------------------------------------------------|
| `[A]`    | appends `A` to the value (if the value is `0`, it is replaced) |
| `[*A]`   | multiplies the value by `A`                                    |
| `[/A]`   | divides the value by `A`, rounded down                         |
| `[A->B]` | replaces every digit `A` in the value with `B`                 |
| `[oct]`  | replaces the value with the digits of its octal representation |
| `[bksp]` | removes the rightmost digit (a single digit becomes `0`)       |

- **Part 1:** sum of every distinct number reachable with **at most 3 button presses**.
- **Part 2:** sum of every distinct number reachable with **any number of presses**, given that the screen shows at most **4 digits**. If a button would push the value past 9999, it does nothing.

## Project structure

```
day05/
├── input.txt            # puzzle input
├── Makefile
├── Operation.java       # a single button and its getResult(value) logic
├── ReadOperations.java  # parses the input into a list of Operation
├── Part1.java           # Part 1 solution
└── Part2.java           # Part 2 solution
```

## Running

Requires Java 21+ (`Operation` uses `case null` in a `switch`) and `make`.

```bash
make run     # compiles and prints "Part1: ..." and "Part2: ..."
make run1    # Part 1 only
make run2    # Part 2 only
make clean   # removes .class files
```

Without `make`:

```bash
javac *.java
java Part1
java Part2
```

Both programs read `input.txt` from the current directory, so run them from inside `day05/`.

## Approach

**Parsing.** `ReadOperations` scans the text, extracts the content of each `[...]`, and picks the `Operation` type from its format (digits only, `A->B`, operator + number, or a word like `oct`/`bksp`).

**Part 1.** BFS from `0`, tracking how many presses each state took and not expanding past 3. Values are unbounded here, so visited values are kept in a `Set` rather than an array.

**Part 2.** Graph reachability: every value from `0` to `9999` is a state and every button is a transition. A plain BFS with a `boolean[10000]` visited array; the answer is the sum of all visited states. At most 10,000 states × number of buttons calls to `getResult`.

## Notes

- In Part 2, a result above 9999 is discarded (the button returns the current value). Make sure this limit does not leak into Part 1, which has no digit limit.
- `[oct]`, `[A]` and `[A->B]` can produce very large numbers, so avoid `NumberFormatException` and overflow before comparing against the limit.