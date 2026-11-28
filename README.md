# PySudoku
 
An object-oriented Sudoku engine in pure Python (3.10+, standard library only). It reads puzzles from text files, validates them, solves them with a hand-written backtracking algorithm, reports whether the solution is unique, and grades a player's submission.
 
## Usage
 
```bash
# Solve a puzzle and check uniqueness
python -m pysudoku solve --file data/puzzle.txt
 
# Solve an NxN puzzle (4x4, 9x9, 16x16, ...)
python -m pysudoku solve-n --file data/puzzle16.txt

# Verify a player's submission against the puzzle
python -m pysudoku verify --puzzle data/puzzle.txt --submission data/player_submission.txt
 
# Help
python -m pysudoku --help
```
 
**Exit codes:** `0` success, `1` invalid/unsolvable board or failed verification, `2` bad arguments or missing file.
 
## Input format
 
Plain text, 9 rows of 9 cells.
 
- Empty cells are `0` or `.`
- Spaces between digits are optional (`530070000` = `5 3 0 0 7 0 0 0 0`)
- Dividers (`|`, `-`, `+`), blank lines and lines starting with `#` are ignored
- Anything else (wrong row count, letters, `10`, `*`) raises `InvalidBoardFormatError`
```
# Sample puzzle (0 = empty)
5 3 0 | 0 7 0 | 0 0 0
6 0 0 | 1 9 5 | 0 0 0
0 9 8 | 0 0 0 | 0 6 0
------+-------+------
...
```
 
### NxN puzzles (`solve-n`)

`solve-n` accepts any square board whose side is a perfect square (4, 9, 16, 25, ...). The first row sets the size, cells must be separated by spaces, and `0` marks an empty cell. For boards larger than 9x9 the uniqueness check is skipped.

> **⚠️ Warning: large puzzles may never finish.** The solver uses plain backtracking, and the search space grows exponentially with board size. A 16x16 puzzle with many empty cells can run for hours, and 25x25 or larger puzzles are practically unsolvable with this engine. Use large boards only when most cells are already filled in.

## Results
 
**Solve mode** reports one of:
 
- `UNIQUE SOLUTION`: a proper Sudoku puzzle
- `MULTIPLE SOLUTIONS`: the puzzle is ambiguous
- `NO SOLUTION`: the clues contradict each other
A starting board with duplicate digits in a row, column or box is rejected before solving (`InvalidBoardError`).
 
**Verify mode** lists problems in this order (rows and columns are 1-based in messages):
 
1. Given cells that were changed
2. Empty cells
3. Duplicates in a row, column or box
The final status is `VALID SOLUTION`, `INCOMPLETE` (only empty cells) or `INVALID SOLUTION`.
 
## How `count_solutions` stops early
 
`Solver.count_solutions(limit=2)` runs the same backtracking search as `solve()`, but when it reaches a full grid it increments a counter and keeps backtracking instead of returning. As soon as the counter reaches `limit` (2 by default), it stops the whole search. Two solutions are enough to tell "unique" from "multiple", and it avoids counting everything (an empty board has about 6.7 × 10²¹ solutions). The solver works on a copy, so the original board is never modified.
 
## Project layout
 
```
pysudoku/
├── board.py        # Board: parsing, validation, printing
├── nboard.py       # NBoard: Board extended to NxN sizes
├── solver.py       # Solver: backtracking, count_solutions
├── nsolver.py      # NSolver: Solver extended to NxN sizes
├── verifier.py     # Verifier + VerificationReport
├── exceptions.py   # SudokuError, InvalidBoardFormatError, InvalidBoardError
└── cli.py          # argparse subcommands, all console output
tests/              # unittest tests for board, solver, verifier
data/               # sample puzzle, submission, multiple-solution, unsolvable and 16x16 boards
```
 
## Tests
 
```bash
python -m unittest discover -s tests -v
```
 