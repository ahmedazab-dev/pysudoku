from pysudoku.exceptions import *
from pysudoku.board import *

class Solver:

    def __init__(self, board):
        """Wrap the board to solve and reset the recursive call counter."""
        self.board = board
        self.calls = 0 

    def solve(self):
        """Return a solved copy of the board, or None if it has no solution."""
        self.calls = 0
        conflict = self.board.find_conflicts()
        if conflict:
            raise InvalidBoardError(conflict)
        
        solve_board = self.board.copy()
        
        if self.backtrack_solve(solve_board):
            return solve_board
        return None
    
    def count_solutions(self, limit=2):
        """Count solutions up to limit, enough to tell unique from multiple."""
        conflicts = self.board.find_conflicts()
        if conflicts:
            raise InvalidBoardError(conflicts)

        solve_board = self.board.copy()
        return self.backtrack_count(solve_board, limit)
    
    def backtrack_solve(self, board):
        """Fill empty cells by backtracking; return True once the board is solved."""
        
        self.calls += 1
        empty_cells = board.empty_cells()
        
        if not empty_cells:
            return True

        r, c = empty_cells[0]

        for num in range(1, 10):

            if self.is_valid_move(board, r, c, num):
                board.set_to_board(r, c, num)

                if self.backtrack_solve(board):
                    return True
                
                board.set_to_board(r, c, 0)

        return False

    @staticmethod
    def is_valid_move(board, r, c, digit):
        """Return True if digit fits at (r, c) without repeating in its row, column or box."""
        
        box_row, box_col = 3 * (r // 3), 3 * (c // 3)
 
        in_row = any(board.get(r, i) == digit for i in range(9))
        in_col = any(board.get(i, c) == digit for i in range(9))
        in_box = any(board.get(i, j) == digit
                 for i in range(box_row, box_row + 3)
                 for j in range(box_col, box_col + 3))

        return not (in_row or in_col or in_box)

    def backtrack_count(self, board, limit):
        """Count solutions by backtracking, stopping once limit is reached."""
        
        empty_cells = board.empty_cells()
        if not empty_cells:
            return 1                   
        r, c = empty_cells[0]
 
        count = 0
        for digit in range(1, 10):
            if self.is_valid_move(board, r, c, digit):
                board.set_to_board(r, c, digit)
                count += self.backtrack_count(board, limit - count)
                board.set_to_board(r, c, 0)
                if count >= limit:
                    break
        return count


