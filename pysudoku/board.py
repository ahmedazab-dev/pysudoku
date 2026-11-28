from .exceptions import *
from pathlib import Path
from math import isqrt

class Board:
    
    def __init__(self, grid=None, givens=None):
        """Create a board from a grid, or an empty 9x9 board if no grid is given."""
        if grid is not None:
            self.grid = [row[:] for row in grid]
            if givens is not None:
                self.givens= [row[:] for row in givens]
            else:
                self.givens = [[cell != 0 for cell in row] for row in grid]
        else:
            self.grid = [[0] * 9 for _ in range(9)]
            self.givens = [[False] * 9 for _ in range(9)]

    @classmethod
    def from_file(cls, path):
        """Load a board from a text file."""
        file_path = Path(path)  
        text = file_path.read_text()
        board = cls()
        board.from_string(text)
        return board

    def from_string(self, text):
        """Parse 9x9 puzzle text into the grid and mark the given cells."""
        rows = []
        for raw_line in text.splitlines():
            line = raw_line.strip()
            if not line or line.startswith("#"):
                continue
        
            cleaned = (line.replace("|", "").replace("-","").replace("+", "").strip())
            if not cleaned:
                continue
        
            cells = cleaned.split()
            row_num = len(rows) + 1

            if len(cells) > 1:
                if len(cells) != 9:
                    raise InvalidBoardFormatError(f"Row {row_num} has {len(cells)} cells, expected 9.")
                row = []
                for c in cells:
                    if c in (".", "0"):
                        row.append(0)
                    elif c in {"1", "2", "3", "4", "5", "6", "7", "8", "9"}:
                        row.append(int(c))
                    else:
                        raise InvalidBoardFormatError(f"Row {row_num} contains invalid character '{c}'.")   

            else:
                compact_line = cells[0]
                row = []
                if len(compact_line) != 9:
                    raise InvalidBoardFormatError(f"Row {row_num} has {len(compact_line)} cells, expected 9.")
            
                for ch in compact_line:
                    if ch in (".","0"):
                        row.append(0)
                    elif ch in "123456789":
                        row.append(int(ch))
                    else:
                        raise InvalidBoardFormatError(f"Row {row_num} contains invalid character '{ch}'.")
            rows.append(row)
        
        if len(rows) != 9:
            raise InvalidBoardFormatError(f"Board has {len(rows)} rows, expected 9.")
        
        self.grid = rows
        self.givens = [[cell != 0 for cell in row] for row in rows]

    def get(self , r , c):
        """Return the value at row r, column c."""
        return self.grid[r][c]

    def set_to_board(self, r , c , value):
        """Set a cell's value; raise ValueError if the cell is a given."""
        if self.givens[r][c]:
            raise ValueError(f"Cannot change given cell at ({r}, {c}).")
        self.grid[r][c] = value

    def is_given(self, r , c):
        """Return True if the cell was filled in the original puzzle."""
        return self.givens[r][c]

    def empty_cells(self):
        """Return (row, col) pairs for every empty cell."""
        cord = []
        for r in range(9):
            for c in range(9):
                if self.get(r,c) == 0:
                    cord.append((r,c))
        return cord
        
    def find_conflicts(self):
        """Return messages for duplicate digits in rows, columns and boxes."""
        conflicts = []
        
        # rows
        for r in range(9):
            seen = set()
            for c in range(9):
                val = self.grid[r][c]
                if val != 0:
                    if val in seen:
                        conflicts.append(f"Row {r + 1} has duplicate digit {val}.")
                    seen.add(val)
        
        # cols
        for c in range(9):
            seen = set()
            for r in range(9):
                val = self.grid[r][c]
                if val != 0:
                    if val in seen:
                        conflicts.append(f"Column {c + 1} has duplicate digit {val}.")
                    seen.add(val)

        for box_idx in range(9):
            box_num = box_idx + 1
            start_r = (box_idx // 3) * 3
            start_c = (box_idx % 3) * 3
            seen = set()

            for r in range(start_r, start_r + 3):
                for c in range(start_c, start_c + 3):
                    val = self.grid[r][c]
                    if val != 0:
                        if val in seen:
                            conflicts.append(f"Box {box_num} has duplicate digit {val}.")
                        seen.add(val)
        
        return conflicts

    def copy(self):
        """Return an independent copy of the board."""
        return Board(self.grid, self.givens)
    
    def __str__(self):
        """Return the board as text with box dividers."""
        lines = []
        for r in range(9):
            if r in (3, 6):
                lines.append("------+-------+------")
            row_vals = [str(self.get(r,c)) for c in range(9)]
            g1 = " ".join(row_vals[0:3])
            g2 = " ".join(row_vals[3:6])
            g3 = " ".join(row_vals[6:9])
            lines.append(f"{g1} | {g2} | {g3}")
        return "\n".join(lines)