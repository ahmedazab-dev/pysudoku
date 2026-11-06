from pathlib import Path

class Board:
    
    def __init__(self):
        pass
    @classmethod
    def from_file(cls, path):
        file_path = Path(path)
        text = file_path.read_text()
        board = cls()
        board.from_string(text)
        return board

    def from_string(self, text):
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
                    elif c in "123456789":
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
                        raise InvalidBoardFormatError(f"Row {row_num} contains invalid character '{c}'.")
            rows.append(row)
        
        if len(rows) != 9:
            raise InvalidBoardFormatError(f"Board has {len(rows)} rows, expected 9.")

    def get(self , r , c):
        pass
    def is_given(self, r , c):
        pass
    def empty_cells(self):
        pass
    def find_conflicts(self):
        pass
    def copy(self):
        pass
    def __str__(self):
        pass