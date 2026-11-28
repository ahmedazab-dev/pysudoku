import unittest

from pysudoku.board import Board
from pysudoku.cli import SOLUTION
from pysudoku.solver import Solver
from pysudoku.exceptions import *
from pysudoku.nboard import NBoard
from pysudoku.nsolver import NSolver

import time 

def analyse(path):
    solver = Solver(Board.from_file(path))
    solution = solver.solve()
    if solution is None:
        return None, SOLUTION[0]
    return solution, SOLUTION[solver.count_solutions()]


class TestSolver(unittest.TestCase):
    
    def test_puzzle_unique_solution(self):
        solution, label = analyse(r"tests/data_test/puzzle.txt")
        valid_solution = Board.from_file(r"tests\data_test\puzzle_solution.txt")
        self.assertTrue(label.startswith("UNIQUE SOLUTION"))
        self.assertEqual(str(solution) , str(valid_solution))

    def test_puzzle_has_multiple_solutions(self):
        solution, label = analyse(r"tests\data_test\puzzle _multisolution.txt")
        self.assertIsNotNone(solution)
        self.assertTrue(label.startswith("MULTIPLE SOLUTIONS"))

    def test_valid_board_but_no_solution(self):
        board = Board.from_file(r"tests/data_test/puzzle_no_solution.txt")
        self.assertEqual(board.find_conflicts(), [])
        solution, label = analyse(r"tests/data_test/puzzle_no_solution.txt")
        self.assertIsNone(solution)
        self.assertTrue(label.startswith("NO SOLUTION"))
    
    def test_empty_board_has_multiple_solutions_in_under_a_second(self):
        start = time.perf_counter()
        solution, label = analyse(r"tests\data_test\puzzle_empty.txt")
        elapsed = time.perf_counter() - start
        self.assertIsNotNone(solution)
        self.assertTrue(label.startswith("MULTIPLE SOLUTIONS"))
        self.assertLess(elapsed, 1.0)

    def test_solve_does_not_modify_original_board(self):
        board = Board.from_file(r"tests\data_test\puzzle.txt")
        empty_before = board.empty_cells()
        self.assertTrue(empty_before)
        Solver(board).solve()
        self.assertEqual(board.empty_cells(), empty_before)

    def test_solves_16x16_puzzle(self):
        board = NBoard.from_file(r"tests\data_test\puzzle_16.txt")

        solution = NSolver(board).solve()

        self.assertIsNotNone(solution)
        self.assertEqual(solution.find_conflicts(), [])
        self.assertEqual(solution.empty_cells(), [])
        for r in range(board.size):
            for c in range(board.size):
                if board.is_given(r, c):
                    self.assertEqual(solution.get(r, c), board.get(r, c))