import unittest

from pysudoku.board import Board
from pysudoku.verifier import Verifier

def verify(path):
    puzzle = Board.from_file(r"tests\data_test\puzzle.txt")
    submission = Board.from_file(path)
    return Verifier(puzzle, submission).verify()

class TestVerifier(unittest.TestCase):
    
    def test_correct_solution_is_valid(self):
        report = verify(r"tests\data_test\puzzle_solution.txt")
        self.assertEqual(report.status, "VALID SOLUTION")
        self.assertEqual(len(report.problems), 0)


    def test_submission_is_invalid(self):
        report = verify(r"tests/data_test/puzzle_wrong_solution.txt")
        self.assertEqual(report.status, "INVALID SOLUTION")
        self.assertTrue(report.problems)


    def test_one_blank_cell_is_incomplete(self):
        report = verify(r"tests\data_test\puzzle_solution_one_blank.txt")
        self.assertEqual(report.status, "INCOMPLETE")

    def test_changed_given_is_invalid(self):
        report = verify(r"tests\data_test\puzzle_change_given.txt")
        self.assertEqual(report.status, "INVALID SOLUTION")
        self.assertEqual(
            report.problems[0],
            "Given at row 1, column 1 was changed from 5 to 3.",
        )