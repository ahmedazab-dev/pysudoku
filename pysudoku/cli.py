import argparse
from pathlib import Path
from pysudoku.board import Board
from pysudoku.solver import Solver
from pysudoku.verifier import Verifier
from pysudoku.exceptions import *

SOLUTION = {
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
    print(f"[+] Loading puzzle from: {args.file}")
    
    file_path = Path(args.file)
    if not file_path.is_file():
        raise FileNotFoundError(f"Sudoku puzzle file not found or invalid: {args.file}")

    sudoku_board = Board.from_file(args.file)

    print("[+] Validating board configuration...", end=" ")
    conflicts = sudoku_board.find_conflicts()
    
    if conflicts:
        print("FAILED")
        for c in conflicts:
            print(f"[!] {c}")
        return 1

    print("OK")

    print("[+] Running Sudoku solver...")
    sudoku_solver = Solver(sudoku_board)
    solution = sudoku_solver.solve()
    
    if solution is None:
        print("[!] " + SOLUTION[0])
        return 1

    print("\n=== SOLUTION FOUND ===")
    print(solution)

    print(f"\n[+] Solution analysis: {SOLUTION[sudoku_solver.count_solutions()]}")
    return 0


def cmd_verify(args):
    print(f"[+] Verifying submission: {args.submission} against puzzle: {args.puzzle}")
    file_submission = Path(args.submission)
    file_puzzle = Path(args.puzzle)

    if not file_submission.is_file():
        raise FileNotFoundError(f"Sudoku submission file not found or invalid: {args.submission}")
    
    if not file_puzzle.is_file():
        raise FileNotFoundError(f"Sudoku puzzle file not found or invalid: {args.puzzle}")

    puzzle = Board.from_file(args.puzzle)
    submission = Board.from_file(args.submission)

    report = Verifier(puzzle, submission).verify()
    print("\n=== VERIFICATION RESULT ===")

    print(f"Status: {report.status}")
    if report.problems:
        print(f"Problems found ({len(report.problems)}):")
        for p in report.problems:
            print(f"  - {p}")
        
    if report.status == "VALID SOLUTION":
        return 0
    else:
        return 1


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        return args.func(args)
    except FileNotFoundError as e:
        print(f"[!] {e}")
        return 2
    except (InvalidBoardFormatError, InvalidBoardError) as e:
        print(f"[!] {e}")
        return 1

        