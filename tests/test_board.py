import unittest
from pathlib import Path

from pysudoku.board import Board
from pysudoku.exceptions import *

class TestBoard(unittest.TestCase):
    
    def test_dotted_format_same_grid_as_sample(self):
        spaced = Board.from_file(r"tests\data_test\puzzle.txt")
        dotted = Board.from_file(r"tests\data_test\puzzle_dotted.txt")
        self.assertEqual(dotted.grid, spaced.grid)

    def test_extra_5_at_row1_and_row4(self):
        duplicated = Board.from_file(r"tests\data_test\puzzle_duplicates.txt")
        self.assertEqual(
                duplicated.find_conflicts(),
                ["Row 5 has duplicate digit 4.","Column 4 has duplicate digit 4.", "Box 2 has duplicate digit 5."],
             )

    def test_eight_rows_only(self):
        with self.assertRaises(InvalidBoardFormatError):
            Board.from_file(r"tests\data_test\puzzle_eight_rows.txt")

    def test_letter_x_test(self):
        with self.assertRaises(InvalidBoardFormatError):
            Board.from_file(r"tests\data_test\puzzle_letter_x.txt")