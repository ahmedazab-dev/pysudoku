class SudokuError(Exception):
    """Base exception for all Sudoku errors."""

class InvalidBoardFormatError(SudokuError):
    """Bad file content"""

class InvalidBoardError(SudokuError):
    """Duplicates in the starting board"""
    def __init__(self, conflicts):
        self.conflicts = conflicts
        super().__init__(f"Invalid board with conflicts: {conflicts}")  