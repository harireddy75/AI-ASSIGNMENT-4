# 🔢 Sudoku Puzzle Solver — CSP

## Problem Statement
Solve a standard **9×9 Sudoku** grid such that:
- Every **row** contains the digits 1–9 exactly once.
- Every **column** contains the digits 1–9 exactly once.
- Every **3×3 box** contains the digits 1–9 exactly once.

## Files
| File | Description |
|---|---|
| `sudoku_csp.py` | Main CSP solver |
| `sudoku_data.json` | Sample puzzles (Easy, Medium, Hard) |
| `README.md` | This file |

## How to Run
```bash
python sudoku_csp.py
```

## How It Works

### CSP Formulation
| CSP Component | Sudoku Mapping |
|---|---|
| **Variables** | 81 cells: (row, col) for row, col ∈ {0..8} |
| **Domain** | Digits 1–9 for empty cells; fixed digit for pre-filled cells |
| **Constraints** | All cells in the same row, column, or 3×3 box must have different values |

### Peers
Each cell has **20 peers** (8 in its row + 8 in its column + 8 in its box − 4 counted twice).
No two peers can share the same digit.

### Algorithm Pipeline

```
Load Puzzle
     │
     ▼
 AC-3 Preprocessing
 (arc consistency — prune obvious contradictions before search)
     │
     ▼
 Backtracking Search
 ┌──────────────────────────────────┐
 │  Select cell using MRV           │
 │  (fewest remaining digit choices)│
 │                                  │
 │  For each candidate digit:       │
 │    Forward Check                 │
 │    (remove digit from all peers) │
 │    If any peer domain empty →    │
 │      backtrack                   │
 │    Else recurse                  │
 └──────────────────────────────────┘
```

#### AC-3 (Arc Consistency Algorithm 3)
- Maintains a queue of arcs `(Xi, Xj)`.
- For each arc, removes values from `Xi`'s domain that are inconsistent with every value in `Xj`'s domain.
- Propagates changes — drastically reduces search space before backtracking starts.

#### MRV (Minimum Remaining Values)
- Chooses the cell with the **fewest legal digits** remaining.
- Tackles hardest constraints first → detects failures early.

#### Forward Checking
- After placing a digit in a cell, immediately removes that digit from all 20 peers' domains.
- If any peer's domain becomes empty → backtrack immediately without going deeper.

## Sample Output
```
==================================================
  Sudoku Solver — CSP with AC-3 + Backtracking
==================================================

─────────────────────────────────────────
  Easy Puzzle
─────────────────────────────────────────

Initial:
  ┌───────┬───────┬───────┐
  │ 5 3 . │ . 7 . │ . . . │
  │ 6 . . │ 1 9 5 │ . . . │
  │ . 9 8 │ . . . │ . 6 . │
  ├───────┼───────┼───────┤
  ...

✅  Solved:
  ┌───────┬───────┬───────┐
  │ 5 3 4 │ 6 7 8 │ 9 1 2 │
  │ 6 7 2 │ 1 9 5 │ 3 4 8 │
  │ 1 9 8 │ 3 4 2 │ 5 6 7 │
  ├───────┼───────┼───────┤
  ...

  Time: 0.0021s | Nodes: 1 | Backtracks: 0
```

## Adding Your Own Puzzle
In `sudoku_data.json`, add a new entry under `"puzzles"`:
```json
{
  "name": "My Custom Puzzle",
  "grid": [
    [0,0,0, 0,0,0, 0,0,0],
    ...
  ]
}
```
Use `0` for empty cells. The grid must be a valid 9×9 array.
