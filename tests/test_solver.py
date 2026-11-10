from pysudoku.exceptions import *
from pysudoku.board import Board
from pysudoku.solver import Solver

board = Board.from_file("data/puzzle.txt")
print("Puzzle:")
print(board)

solver = Solver(board)

solution = solver.solve()

if solution is None:
    print("\nNo solution found.")
else:
    print("\nSolution:")
    print(solution)

print("\nSolution count (up to 2):", solver.count_solutions())