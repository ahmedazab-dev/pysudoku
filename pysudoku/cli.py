import argparse
import time
from pathlib import Path
from pysudoku.board import Board
from pysudoku.solver import Solver
from pysudoku.verifier import Verifier
from pysudoku.exceptions import *
from pysudoku.nboard import NBoard
from pysudoku.nsolver import NSolver

SOLUTION = {
    0: "NO SOLUTION (the clues contradict each other).",
    1: "UNIQUE SOLUTION (exactly 1 solution exists).",
    2: "MULTIPLE SOLUTIONS (the puzzle is ambiguous).",
}


def build_parser():
    """Build the argument parser with the solve, verify and solve-n commands."""
    parser = argparse.ArgumentParser(prog="pysudoku", description="Sudoku solver")
    sub = parser.add_subparsers(dest="command", required=True)

    p_solve = sub.add_parser("solve", help="solve a puzzle")
    p_solve.add_argument("--file", required=True, help="path to the puzzle file")
    p_solve.set_defaults(func=cmd_solve, board_cls=Board, solver_cls=Solver)

    p_verify = sub.add_parser("verify", help="verify a submission against a puzzle")
    p_verify.add_argument("--puzzle", required=True, help="path to the puzzle file")
    p_verify.add_argument("--submission", required=True, help="path to the submission file")
    p_verify.set_defaults(func=cmd_verify)

    p_solve_n = sub.add_parser("solve-n", help="solve an NxN puzzle (4x4, 9x9, 16x16...)")
    p_solve_n.add_argument("--file", required=True, help="path to the puzzle file")
    p_solve_n.set_defaults(func=cmd_solve, board_cls=NBoard, solver_cls=NSolver)

    return parser


def cmd_solve(args):
    """Load, validate and solve a puzzle file, then return the exit code."""
    print(f"[+] Loading puzzle from: {args.file}")
    
    file_path = Path(args.file)
    if not file_path.is_file():
        raise FileNotFoundError(f"Sudoku puzzle file not found or invalid: {args.file}")

    sudoku_board = args.board_cls.from_file(args.file)

    if args.board_cls is NBoard:
        print(f"[+] Detected {sudoku_board.size}x{sudoku_board.size} board "
              f"({sudoku_board.box}x{sudoku_board.box} boxes)")

    print("[+] Validating board configuration...", end=" ")
    conflicts = sudoku_board.find_conflicts()

    if conflicts:
        print("FAILED")
        for c in conflicts:
            print(f"[!] {c}")
        return 1

    print("OK")

    print("[+] Running Sudoku solver...")
    sudoku_solver = args.solver_cls(sudoku_board)
    
    start = time.perf_counter()
    solution = sudoku_solver.solve()
    elapsed = time.perf_counter() - start
    
    if solution is None:
        print("[!] " + SOLUTION[0])
        print(f"[+] Time taken: {elapsed:.3f} seconds")
        print(f"[+] Recursive calls: {sudoku_solver.calls:,}")
        return 1

    print("\n=== SOLUTION FOUND ===")
    print(solution)

    size = getattr(sudoku_board, "size", 9) 

    if size > 9:
        print("\n[+] Solution analysis: skipped (board larger than 9x9)")
        print(f"[+] Time taken: {elapsed:.3f} seconds")
        print(f"[+] Recursive calls: {sudoku_solver.calls:,}\n")
        return 0

    count = sudoku_solver.count_solutions()

    print(f"\n[+] Solution analysis: {SOLUTION[count]}  ({elapsed:.3f} seconds)")
    print(f"[+] Recursive calls: {sudoku_solver.calls:,}\n")
    return 0


def cmd_verify(args):
    """Check a player's submission against a puzzle, then return the exit code."""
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
    """Parse CLI arguments, run the chosen command and turn errors into exit codes."""
    args = build_parser().parse_args(argv)
    try:
        return args.func(args)
    except FileNotFoundError as e:
        print(f"[!] {e}")
        return 2
    except (InvalidBoardFormatError, InvalidBoardError) as e:
        print(f"[!] {e}")
        return 1
