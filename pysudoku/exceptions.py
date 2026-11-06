class SudokuError(Exception):
    """Base exception for all Sudoku errors."""

class InvalidBoardFormatError(SudokuError):
    """Bad file content"""

class InvalidBoardError(SudokuError):
    """Duplicates in the starting board"""