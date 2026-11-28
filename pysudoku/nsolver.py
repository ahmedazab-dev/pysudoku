from pysudoku.solver import Solver


class NSolver(Solver):

    @staticmethod
    def is_valid_move(board, r, c, digit): 
        """Return True if digit fits at (r, c) on an NxN board."""
        size, box = board.size, board.box
        box_row, box_col = box * (r // box), box * (c // box)

        in_row = any(board.get(r, i) == digit for i in range(size))
        in_col = any(board.get(i, c) == digit for i in range(size))
        in_box = any(board.get(i, j) == digit
                     for i in range(box_row, box_row + box)
                     for j in range(box_col, box_col + box))

        return not (in_row or in_col or in_box)

    def backtrack_solve(self, board):
        """Fill empty cells of an NxN board by backtracking; return True when solved."""
        self.calls += 1
        empty_cells = board.empty_cells()
        if not empty_cells:
            return True

        r, c = empty_cells[0]

        for num in range(1, board.size + 1):
            if self.is_valid_move(board, r, c, num):
                board.set_to_board(r, c, num)

                if self.backtrack_solve(board):
                    return True

                board.set_to_board(r, c, 0)

        return False

    def backtrack_count(self, board, limit):
        """Count NxN solutions by backtracking, stopping once limit is reached."""
        empty_cells = board.empty_cells()
        if not empty_cells:
            return 1

        r, c = empty_cells[0]

        count = 0
        for digit in range(1, board.size + 1):
            if self.is_valid_move(board, r, c, digit):
                board.set_to_board(r, c, digit)
                count += self.backtrack_count(board, limit - count)
                board.set_to_board(r, c, 0)
                if count >= limit:
                    break
        return count