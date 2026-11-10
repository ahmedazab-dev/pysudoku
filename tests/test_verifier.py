from pysudoku.exceptions import *
from pysudoku.board import Board
from pysudoku.solver import Solver
from pysudoku.verifier import Verifier

puzzle = Board.from_file("data/puzzle.txt")
submission = Board.from_file("data/player_submission.txt")


solver = Solver(puzzle)
solution = solver.solve()

report = Verifier(puzzle, submission).verify()

print(report.status)
for p in report.problems:
    print(f"  - {p}")