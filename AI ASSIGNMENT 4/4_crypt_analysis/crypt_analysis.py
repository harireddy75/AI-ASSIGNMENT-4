"""
Crypt-Arithmetic Puzzle Solver using CSP (Constraint Satisfaction Problem).
Solves puzzles like:
    SEND + MORE = MONEY   (classic from Fig 5.2a)
    TWO + TWO = FOUR
    BASE + BALL = GAMES

Each letter maps to a unique digit (0–9).
Leading digits of each word cannot be zero.
"""

import json
import itertools
from time import time


# ─────────────────────────────────────────────
# 1. Load puzzles from JSON
# ─────────────────────────────────────────────
def load_puzzles(filepath="crypt_data.json"):
    with open(filepath) as f:
        return json.load(f)["puzzles"]


# ─────────────────────────────────────────────
# 2. Parse the puzzle
# ─────────────────────────────────────────────
def parse_puzzle(addends, result):
    """
    Extract unique letters, identify leading letters,
    and build the numeric constraint function.
    """
    all_words = addends + [result]
    unique_letters = list(dict.fromkeys(
        ch for word in all_words for ch in word
    ))
    leading_letters = {word[0] for word in all_words}
    return unique_letters, leading_letters


def word_to_number(word, assignment):
    """Convert a word to its numeric value given a letter→digit mapping."""
    num = 0
    for ch in word:
        num = num * 10 + assignment[ch]
    return num


def check_constraint(addends, result, assignment):
    """Verify: sum of addends == result."""
    total = sum(word_to_number(w, assignment) for w in addends)
    return total == word_to_number(result, assignment)


# ─────────────────────────────────────────────
# 3. CSP Backtracking Solver
# ─────────────────────────────────────────────
def backtrack_crypt(letters, leading, addends, result,
                    assignment, used_digits, stats):
    if len(assignment) == len(letters):
        stats["nodes"] += 1
        return check_constraint(addends, result, assignment)

    stats["nodes"] += 1
    letter = letters[len(assignment)]  # assign in order

    for digit in range(10):
        if digit in used_digits:
            continue
        if digit == 0 and letter in leading:
            continue    # Leading letter cannot be 0

        assignment[letter] = digit
        used_digits.add(digit)

        if backtrack_crypt(letters, leading, addends, result,
                           assignment, used_digits, stats):
            return True

        del assignment[letter]
        used_digits.discard(digit)
        stats["backtracks"] += 1

    return False


# ─────────────────────────────────────────────
# 4. Solve & display
# ─────────────────────────────────────────────
def display_solution(addends, result, assignment):
    print("\n  Letter → Digit mapping:")
    for letter, digit in sorted(assignment.items()):
        print(f"    {letter} = {digit}")

    print("\n  Verification:")
    nums = [word_to_number(w, assignment) for w in addends]
    res  = word_to_number(result, assignment)
    addend_strs = " + ".join(
        f"{w} ({word_to_number(w, assignment)})" for w in addends
    )
    print(f"    {addend_strs} = {result} ({res})")

    total = sum(nums)
    status = "✅" if total == res else "❌"
    print(f"    {' + '.join(map(str, nums))} = {res}  {status}")


def solve_puzzle(puzzle):
    addends = [w.upper() for w in puzzle["addends"]]
    result  = puzzle["result"].upper()
    name    = puzzle["name"]

    print(f"\n{'─'*50}")
    print(f"  {name}")
    expr = " + ".join(addends) + " = " + result
    print(f"  {expr}")
    print(f"{'─'*50}")

    letters, leading = parse_puzzle(addends, result)
    print(f"  Unique letters : {letters}")
    print(f"  Leading letters: {sorted(leading)}")
    print(f"  Search space   : P(10,{len(letters)}) = "
          f"{__import__('math').perm(10, len(letters)):,} permutations")

    assignment  = {}
    used_digits = set()
    stats       = {"nodes": 0, "backtracks": 0}

    start = time()
    found = backtrack_crypt(letters, leading, addends, result,
                            assignment, used_digits, stats)
    elapsed = time() - start

    print(f"\n  Nodes explored: {stats['nodes']:,} | "
          f"Backtracks: {stats['backtracks']:,} | "
          f"Time: {elapsed:.4f}s")

    if found:
        print("\n✅  Solution found!")
        display_solution(addends, result, assignment)
    else:
        print("\n❌  No solution exists for this puzzle.")

    return assignment if found else None


def solve(filepath="crypt_data.json"):
    puzzles = load_puzzles(filepath)
    print("=" * 50)
    print("  Crypt-Arithmetic Puzzle Solver — CSP")
    print("=" * 50)
    for puzzle in puzzles:
        solve_puzzle(puzzle)
    print()


if __name__ == "__main__":
    solve("crypt_data.json")
