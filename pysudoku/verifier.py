from dataclasses import dataclass

@dataclass
class VerificationReport:
    status: str
    problems : list[str]

class Verifier:

    def __init__(self, puzzle, submission):
        """Store the original puzzle and the player's submission."""
        self.puzzle = puzzle
        self.submission = submission

    def verify(self):
        """Check for changed givens, empty cells and duplicates; return a VerificationReport."""
        problems = []
        broken = False
        empty = False
        # changed givens
        for r in range(9):
            for c in range(9):
                if self.puzzle.is_given(r, c) and self.submission.get(r, c) != self.puzzle.get(r, c):
                    problems.append(f"Given at row {r + 1}, column {c + 1} was changed from {self.puzzle.get(r, c)} to {self.submission.get(r, c)}.")
                    broken = True
                    
        # empty cells
        for r, c in self.submission.empty_cells():
            problems.append(f"Cell at row {r + 1}, column {c + 1} is empty.")
            empty = True

        # Duplicates

        conflicts = self.submission.find_conflicts()
        
        if conflicts:
            problems.extend(conflicts)
            broken = True

        if broken:
            status = "INVALID SOLUTION"
        elif empty:
            status = "INCOMPLETE"
        else:
            status = "VALID SOLUTION"

        return VerificationReport(status, problems)