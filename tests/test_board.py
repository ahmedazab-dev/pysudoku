from pysudoku.board import Board
from pysudoku.exceptions import InvalidBoardFormatError

board = Board.from_file("data/puzzle.txt")
print("Puzzle:")
print(board)