"""
Sudoku Puzzle Solver using CSP (Constraint Satisfaction Problem).
Implements Backtracking + MRV + Forward Checking + AC-3 arc consistency.
"""

import json
import time
import copy


# ─────────────────────────────────────────────
# 1. Load puzzle from JSON
# ─────────────────────────────────────────────
def load_puzzle(filepath="sudoku_data.json"):
    with open(filepath) as f:
        data = json.load(f)
    return data["puzzles"]


# ─────────────────────────────────────────────
# 2. Sudoku Setup
# ─────────────────────────────────────────────
DIGITS = list(range(1, 10))
CELLS = [(r, c) for r in range(9) for c in range(9)]


def get_peers(cell):
    """Return all cells that share a row, column, or 3x3 box with 'cell'."""
    r, c = cell
    row_peers  = {(r, col) for col in range(9)}
    col_peers  = {(row, c) for row in range(9)}
    box_r, box_c = (r // 3) * 3, (c // 3) * 3
    box_peers  = {(box_r + dr, box_c + dc) for dr in range(3) for dc in range(3)}
    all_peers  = (row_peers | col_peers | box_peers) - {cell}
    return all_peers


PEERS = {cell: get_peers(cell) for cell in CELLS}


def grid_to_domains(grid):
    """
    Convert a 9×9 grid (0 = empty) into a domains dict.
    Pre-filled cells have a single-value domain.
    Empty cells start with {1..9}.
    """
    domains = {}
    for r in range(9):
        for c in range(9):
            val = grid[r][c]
            domains[(r, c)] = [val] if val != 0 else list(DIGITS)
    return domains


# ─────────────────────────────────────────────
# 3. AC-3 Arc Consistency
# ─────────────────────────────────────────────
def ac3(domains):
    """Reduce domains using arc consistency before backtracking."""
    queue = [(xi, xj) for xi in CELLS for xj in PEERS[xi]]

    while queue:
        xi, xj = queue.pop(0)
        if revise(domains, xi, xj):
            if not domains[xi]:
                return False   # Domain wiped out
            for xk in PEERS[xi] - {xj}:
                queue.append((xk, xi))
    return True


def revise(domains, xi, xj):
    """Remove values from domains[xi] that have no support in domains[xj]."""
    revised = False
    for val in list(domains[xi]):
        # If every value in xj's domain conflicts with val, remove val
        if all(val == v for v in domains[xj]):
            domains[xi].remove(val)
            revised = True
    return revised


# ─────────────────────────────────────────────
# 4. Backtracking Search
# ─────────────────────────────────────────────
def select_unassigned(domains, assignment):
    """MRV: pick the unassigned cell with fewest remaining values."""
    unassigned = [c for c in CELLS if c not in assignment and len(domains[c]) > 1]
    if not unassigned:
        return None
    return min(unassigned, key=lambda c: len(domains[c]))


def is_solved(assignment):
    return len(assignment) == 81 or all(len(d) == 1 for d in assignment.values())


def forward_check(cell, val, domains):
    """Propagate: remove val from peers' domains."""
    new_domains = copy.deepcopy(domains)
    new_domains[cell] = [val]
    for peer in PEERS[cell]:
        if val in new_domains[peer]:
            new_domains[peer].remove(val)
            if not new_domains[peer]:
                return None
    return new_domains


def backtrack(domains, stats):
    # Check if solved (all domains have exactly one value)
    if all(len(d) == 1 for d in domains.values()):
        return domains

    stats["nodes"] += 1
    cell = min(
        [c for c in CELLS if len(domains[c]) > 1],
        key=lambda c: len(domains[c])
    )

    for val in domains[cell]:
        new_domains = forward_check(cell, val, domains)
        if new_domains is not None:
            result = backtrack(new_domains, stats)
            if result is not None:
                return result
        stats["backtracks"] += 1

    return None


# ─────────────────────────────────────────────
# 5. Display helpers
# ─────────────────────────────────────────────
def print_grid(grid_data, label=""):
    if label:
        print(f"\n{label}")
    print("  ┌───────┬───────┬───────┐")
    for r in range(9):
        if r in (3, 6):
            print("  ├───────┼───────┼───────┤")
        row_str = "  │"
        for c in range(9):
            val = grid_data[r][c] if isinstance(grid_data[r][c], int) else 0
            row_str += f" {val if val else '.'}"
            if c in (2, 5):
                row_str += " │"
        row_str += " │"
        print(row_str)
    print("  └───────┴───────┴───────┘")


def domains_to_grid(domains):
    grid = [[0] * 9 for _ in range(9)]
    for (r, c), vals in domains.items():
        grid[r][c] = vals[0] if len(vals) == 1 else 0
    return grid


# ─────────────────────────────────────────────
# 6. Main solver
# ─────────────────────────────────────────────
def solve_puzzle(puzzle, name="Puzzle"):
    print(f"\n{'─'*40}")
    print(f"  {name}")
    print(f"{'─'*40}")
    print_grid(puzzle, "Initial:")

    domains = grid_to_domains(puzzle)
    stats = {"nodes": 0, "backtracks": 0}

    # AC-3 preprocessing
    if not ac3(domains):
        print("❌  AC-3 detected inconsistency. No solution.")
        return None

    start = time.time()
    solution_domains = backtrack(domains, stats)
    elapsed = time.time() - start

    if solution_domains:
        solution_grid = domains_to_grid(solution_domains)
        print_grid(solution_grid, "✅  Solved:")
        print(f"\n  Time: {elapsed:.4f}s | Nodes: {stats['nodes']} | Backtracks: {stats['backtracks']}")
        return solution_grid
    else:
        print("❌  No solution found.")
        return None


def solve(filepath="sudoku_data.json"):
    puzzles = load_puzzle(filepath)
    print("=" * 50)
    print("  Sudoku Solver — CSP with AC-3 + Backtracking")
    print("=" * 50)

    for puzzle_info in puzzles:
        solve_puzzle(puzzle_info["grid"], name=puzzle_info["name"])


if __name__ == "__main__":
    solve("sudoku_data.json")
