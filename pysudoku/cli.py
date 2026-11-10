import argparse
import pysudoku.solver as solver
import pysudoku.board as board  
import pysudoku.verifier as verifier
import exceptions


Solution = {
    0: "NO SOLUTION (the clues contradict each other).",
    1: "UNIQUE SOLUTION (exactly 1 solution exists).",
    2: "MULTIPLE SOLUTIONS (the puzzle is ambiguous).",
}


def build_parser():
    parser = argparse.ArgumentParser(prog="pysudoku", description="Sudoku solver")
    sub = parser.add_subparsers(dest="command", required=True)

    p_solve = sub.add_parser("solve", help="solve a puzzle")
    p_solve.add_argument("--file", required=True, help="path to the puzzle file")
    p_solve.set_defaults(func=cmd_solve)

    p_verify = sub.add_parser("verify", help="verify a submission against a puzzle")
    p_verify.add_argument("--puzzle", required=True, help="path to the puzzle file")
    p_verify.add_argument("--submission", required=True, help="path to the submission file")
    p_verify.set_defaults(func=cmd_verify)

    return parser


def cmd_solve(args):
    pass
    

def cmd_verify(args):
    pass