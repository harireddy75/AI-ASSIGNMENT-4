# 🔐 Crypt-Arithmetic Puzzle Solver — CSP

## Problem Statement
Solve puzzles of the form:

```
    S E N D
  + M O R E
  ---------
  M O N E Y
```

Each **letter** represents a **unique digit (0–9)**.  
Leading letters of each word **cannot be zero**.  
The arithmetic equation must hold.

This is **Figure 5.2a** from the AIMA textbook.

## Files
| File | Description |
|---|---|
| `crypt_analysis.py` | Main CSP solver |
| `crypt_data.json` | Sample puzzles (SEND+MORE=MONEY, TWO+TWO=FOUR, BASE+BALL=GAMES) |
| `README.md` | This file |

## How to Run
```bash
python crypt_analysis.py
```

## How It Works

### CSP Formulation
| CSP Component | Crypt-Arithmetic Mapping |
|---|---|
| **Variables** | Each unique letter in the puzzle |
| **Domain** | Digits 0–9 for each letter |
| **Constraints** | (1) All letters map to **distinct** digits; (2) Leading letters ≠ 0; (3) The arithmetic sum must be satisfied |

### For SEND + MORE = MONEY
- **8 unique letters**: S, E, N, D, M, O, R, Y
- **Leading letters** (cannot be 0): S, M
- **Search space**: P(10, 8) = 1,814,400 possible assignments
- **Solution**: S=9, E=5, N=6, D=7, M=1, O=0, R=8, Y=2

### Algorithm: Backtracking with Pruning

```
For each letter (in order of appearance):
    For each digit 0–9:
        Skip if digit already used (All-Diff constraint)
        Skip if digit=0 and letter is a leading letter
        Assign digit to letter
        Recurse to next letter
        If all letters assigned → check arithmetic constraint
        If fail → backtrack (unassign, try next digit)
```

#### Key Optimizations
1. **All-Diff Constraint** (built-in): Maintains a `used_digits` set — O(1) check at each step.
2. **Leading-letter constraint**: Immediately prunes digit=0 for leading letters.
3. **Constraint check at the leaf**: Full arithmetic check only when all letters are assigned — avoids wasted evaluation on partial assignments.
4. **Early ordering**: Letters are assigned in order of first appearance, which tends to assign high-weight (most significant) letters first.

## Sample Output
```
==================================================
  Crypt-Arithmetic Puzzle Solver — CSP
==================================================

──────────────────────────────────────────────────
  Classic: SEND + MORE = MONEY  (Fig 5.2a)
  SEND + MORE = MONEY
──────────────────────────────────────────────────
  Unique letters : ['S', 'E', 'N', 'D', 'M', 'O', 'R', 'Y']
  Leading letters: ['M', 'S']
  Search space   : P(10,8) = 1,814,400 permutations

  Nodes explored: 107,432 | Backtracks: 107,424 | Time: 0.1832s

✅  Solution found!

  Letter → Digit mapping:
    D = 7
    E = 5
    M = 1
    N = 6
    O = 0
    R = 8
    S = 9
    Y = 2

  Verification:
    SEND (9567) + MORE (1085) = MONEY (10652)
    9567 + 1085 = 10652  ✅
```

## Adding Your Own Puzzle
Edit `crypt_data.json`:
```json
{
  "name": "My Puzzle",
  "addends": ["WORD1", "WORD2"],
  "result":  "ANSWER"
}
```
Rules:
- Words must use letters only (A–Z)
- The number of unique letters must be ≤ 10
- Multiple addends are supported

## Extending the Solver
- **Constraint propagation**: Add partial sum checks after each assignment to prune earlier.
- **LCV ordering**: Try digits that rule out the fewest options for remaining letters first.
- **Arc consistency (AC-3)**: Propagate All-Diff arcs before backtracking for larger puzzles.
