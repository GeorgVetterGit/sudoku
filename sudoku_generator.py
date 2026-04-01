"""Sudoku Generator – creates valid Sudoku puzzles with configurable difficulty."""

import random
from copy import deepcopy
from typing import Optional


# ── helpers ───────────────────────────────────────────────────────────────────

def _is_valid(grid: list[list[int]], row: int, col: int, num: int) -> bool:
    """Return True if placing *num* at (row, col) violates no Sudoku rule."""
    if num in grid[row]:
        return False
    if num in (grid[r][col] for r in range(9)):
        return False
    br, bc = (row // 3) * 3, (col // 3) * 3
    for r in range(br, br + 3):
        for c in range(bc, bc + 3):
            if grid[r][c] == num:
                return False
    return True


def _empty_grid() -> list[list[int]]:
    return [[0] * 9 for _ in range(9)]


# ── solver ────────────────────────────────────────────────────────────────────

def solve(grid: list[list[int]], randomize: bool = False) -> bool:
    """Solve *grid* in-place via backtracking.  Return True if a solution exists."""
    for row in range(9):
        for col in range(9):
            if grid[row][col] != 0:
                continue
            candidates = list(range(1, 10))
            if randomize:
                random.shuffle(candidates)
            for num in candidates:
                if _is_valid(grid, row, col, num):
                    grid[row][col] = num
                    if solve(grid, randomize):
                        return True
                    grid[row][col] = 0
            return False
    return True


def count_solutions(grid: list[list[int]], limit: int = 2) -> int:
    """Count solutions up to *limit* (stops early – used to check uniqueness)."""
    count = 0
    for row in range(9):
        for col in range(9):
            if grid[row][col] != 0:
                continue
            for num in range(1, 10):
                if _is_valid(grid, row, col, num):
                    grid[row][col] = num
                    count += count_solutions(grid, limit)
                    grid[row][col] = 0
                    if count >= limit:
                        return count
            return count
    return 1


# ── generator ─────────────────────────────────────────────────────────────────

# Number of cells to *remove* per difficulty
_CLUES_REMOVED = {
    "easy":   35,
    "medium": 45,
    "hard":   52,
    "expert": 58,
}


def generate(difficulty: str = "medium") -> tuple[list[list[int]], list[list[int]]]:
    """Generate a Sudoku puzzle.

    Parameters
    ----------
    difficulty : {"easy", "medium", "hard", "expert"}

    Returns
    -------
    puzzle : 9×9 grid with 0 for empty cells
    solution : fully solved 9×9 grid
    """
    difficulty = difficulty.lower()
    if difficulty not in _CLUES_REMOVED:
        raise ValueError(f"difficulty must be one of {list(_CLUES_REMOVED)}")

    # Build a complete, randomised solution
    solution = _empty_grid()
    solve(solution, randomize=True)

    puzzle = deepcopy(solution)
    cells = list(range(81))
    random.shuffle(cells)

    removed = 0
    target = _CLUES_REMOVED[difficulty]

    for idx in cells:
        if removed >= target:
            break
        r, c = divmod(idx, 9)
        backup = puzzle[r][c]
        puzzle[r][c] = 0

        # Keep puzzle uniquely solvable
        test = deepcopy(puzzle)
        if count_solutions(test) != 1:
            puzzle[r][c] = backup
        else:
            removed += 1

    return puzzle, solution


# ── display ───────────────────────────────────────────────────────────────────

def display(grid: list[list[int]], title: str = "") -> None:
    """Pretty-print a Sudoku grid to stdout."""
    if title:
        print(f"\n{title}")
    border = "╔═══════╦═══════╦═══════╗"
    middle = "╠═══════╬═══════╬═══════╣"
    bottom = "╚═══════╩═══════╩═══════╝"

    print(border)
    for r, row in enumerate(grid):
        if r > 0 and r % 3 == 0:
            print(middle)
        line = "║"
        for c, val in enumerate(row):
            line += f" {'.' if val == 0 else val}"
            if c % 3 == 2:
                line += " ║"
        print(line)
    print(bottom)


# ── CLI entry point ───────────────────────────────────────────────────────────

def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description="Sudoku Generator")
    parser.add_argument(
        "-d", "--difficulty",
        choices=list(_CLUES_REMOVED),
        default="medium",
        help="Puzzle difficulty (default: medium)",
    )
    parser.add_argument(
        "--show-solution",
        action="store_true",
        help="Print the solution after the puzzle",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=None,
        help="Random seed for reproducible puzzles",
    )
    args = parser.parse_args()

    if args.seed is not None:
        random.seed(args.seed)

    puzzle, solution = generate(args.difficulty)

    display(puzzle, title=f"Sudoku – {args.difficulty.capitalize()}")
    clues = sum(1 for r in puzzle for v in r if v != 0)
    print(f"  Clues: {clues}  |  Empty cells: {81 - clues}\n")

    if args.show_solution:
        display(solution, title="Solution")
        print()


if __name__ == "__main__":
    main()
