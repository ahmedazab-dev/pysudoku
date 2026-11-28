from math import isqrt
from pysudoku.board import Board
from pysudoku.exceptions import *


class NBoard(Board):

    def __init__(self, grid=None, givens=None):
        """Create an NxN board and store its size and box size."""
        super().__init__(grid, givens)
        self.size = len(self.grid)
        self.box = isqrt(self.size)

    def from_string(self, text):
        """Parse NxN puzzle text; the first row sets the board size."""
        rows = []
        size = None

        for raw_line in text.splitlines():
            line = raw_line.strip()
            if not line or line.startswith("#"):
                continue

            cleaned = (line.replace("|", "").replace("-", "").replace("+", "").strip())
            if not cleaned:
                continue

            cells = cleaned.split()
            row_num = len(rows) + 1

            # the first row decides the board size
            if size is None:
                size = len(cells)
                if isqrt(size) ** 2 != size:
                    raise InvalidBoardFormatError(f"Row 1 has {size} cells, expected a perfect square (4, 9, 16, 25...).")

            if len(cells) != size:
                raise InvalidBoardFormatError(f"Row {row_num} has {len(cells)} cells, expected {size}.")

            row = []
            for c in cells:
                if c.isdigit() and int(c) <= size:
                    row.append(int(c))
                else:
                    raise InvalidBoardFormatError(f"Row {row_num} contains invalid value '{c}'.")
            rows.append(row)

        if size is None or len(rows) != size:
            raise InvalidBoardFormatError(f"Board has {len(rows)} rows, expected {size}.")

        self.grid = rows
        self.givens = [[cell != 0 for cell in row] for row in rows]
        self.size = size
        self.box = isqrt(size)

    def empty_cells(self):
        """Return (row, col) pairs for every empty cell."""
        cord = []
        for r in range(self.size):
            for c in range(self.size):
                if self.get(r, c) == 0:
                    cord.append((r, c))
        return cord

    def find_conflicts(self):
        """Return messages for duplicate digits in rows, columns and boxes."""
        conflicts = []

        # rows
        for r in range(self.size):
            seen = set()
            for c in range(self.size):
                val = self.grid[r][c]
                if val != 0:
                    if val in seen:
                        conflicts.append(f"Row {r + 1} has duplicate digit {val}.")
                    seen.add(val)

        # cols
        for c in range(self.size):
            seen = set()
            for r in range(self.size):
                val = self.grid[r][c]
                if val != 0:
                    if val in seen:
                        conflicts.append(f"Column {c + 1} has duplicate digit {val}.")
                    seen.add(val)

        # boxes
        for box_idx in range(self.size):
            box_num = box_idx + 1
            start_r = (box_idx // self.box) * self.box
            start_c = (box_idx % self.box) * self.box
            seen = set()

            for r in range(start_r, start_r + self.box):
                for c in range(start_c, start_c + self.box):
                    val = self.grid[r][c]
                    if val != 0:
                        if val in seen:
                            conflicts.append(f"Box {box_num} has duplicate digit {val}.")
                        seen.add(val)

        return conflicts

    def copy(self):
        """Return an independent copy of the board."""
        return NBoard(self.grid, self.givens)

    def __str__(self):
        """Return the board as text with box dividers sized to N."""
        n = self.box
        w = len(str(self.size))             
        group_w = n * w + (n - 1)
        lines = []
        for r in range(self.size):
            if r and r % n == 0:
                lines.append("-+-".join(["-" * group_w] * n))
            row_vals = [str(self.get(r, c)).rjust(w) for c in range(self.size)]
            groups = [" ".join(row_vals[i:i + n]) for i in range(0, self.size, n)]
            lines.append(" | ".join(groups))
        return "\n".join(lines)