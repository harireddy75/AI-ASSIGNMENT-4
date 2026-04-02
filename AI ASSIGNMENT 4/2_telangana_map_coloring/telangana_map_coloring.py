"""
Map Coloring Problem using CSP (Constraint Satisfaction Problem)
for the 33 districts of Telangana, India.
"""

import json
import random


# ─────────────────────────────────────────────
# 1. Load problem definition from JSON
# ─────────────────────────────────────────────
def load_problem(filepath="telangana_data.json"):
    with open(filepath) as f:
        data = json.load(f)
    return data["districts"], data["neighbors"], data["colors"]


# ─────────────────────────────────────────────
# 2. CSP Backtracking Solver (same engine as Australia)
# ─────────────────────────────────────────────
def is_consistent(variable, color, assignment, neighbors):
    for neighbor in neighbors.get(variable, []):
        if neighbor in assignment and assignment[neighbor] == color:
            return False
    return True


def select_unassigned_variable(variables, assignment, neighbors, domains):
    """MRV + Degree heuristic tie-breaker."""
    unassigned = [v for v in variables if v not in assignment]
    # Primary: fewest remaining values; tie-break: most neighbors
    return min(
        unassigned,
        key=lambda var: (len(domains[var]), -len(neighbors.get(var, [])))
    )


def forward_check(variable, color, domains, neighbors):
    new_domains = {v: list(d) for v, d in domains.items()}
    for neighbor in neighbors.get(variable, []):
        if color in new_domains[neighbor]:
            new_domains[neighbor].remove(color)
            if not new_domains[neighbor]:
                return None
    return new_domains


def backtrack(variables, assignment, domains, neighbors, stats):
    if len(assignment) == len(variables):
        return assignment

    stats["nodes"] += 1
    var = select_unassigned_variable(variables, assignment, neighbors, domains)

    for color in domains[var]:
        if is_consistent(var, color, assignment, neighbors):
            assignment[var] = color
            new_domains = forward_check(var, color, domains, neighbors)

            if new_domains is not None:
                result = backtrack(variables, assignment, new_domains, neighbors, stats)
                if result is not None:
                    return result

            del assignment[var]
            stats["backtracks"] += 1

    return None


def solve(filepath="telangana_data.json"):
    districts, neighbors, colors = load_problem(filepath)
    domains = {d: list(colors) for d in districts}
    stats = {"nodes": 0, "backtracks": 0}

    print("=" * 60)
    print("  Telangana Districts Map Coloring — CSP Solver")
    print("=" * 60)
    print(f"\nTotal Districts : {len(districts)}")
    print(f"Colors available: {colors}\n")

    solution = backtrack(districts, {}, domains, neighbors, stats)

    if solution:
        print(f"✅  Solution found! (nodes explored: {stats['nodes']}, "
              f"backtracks: {stats['backtracks']})\n")

        # Print grouped by color
        color_groups = {}
        for district, color in solution.items():
            color_groups.setdefault(color, []).append(district)

        print("Districts grouped by color:")
        for color, dists in sorted(color_groups.items()):
            print(f"\n  [{color}]")
            for d in sorted(dists):
                print(f"    • {d}")

        print()
        verify(solution, neighbors)
    else:
        print("❌  No solution exists with the given colors.")

    return solution


# ─────────────────────────────────────────────
# 3. Verify solution
# ─────────────────────────────────────────────
def verify(solution, neighbors):
    print("\nVerification:")
    conflicts = []
    seen = set()
    for district, color in solution.items():
        for neighbor in neighbors.get(district, []):
            pair = tuple(sorted([district, neighbor]))
            if pair not in seen and solution.get(neighbor) == color:
                conflicts.append((district, neighbor, color))
            seen.add(pair)

    if conflicts:
        for d1, d2, c in conflicts:
            print(f"  ❌ Conflict: {d1} and {d2} both colored {c}")
    else:
        print("  ✅ All 33 districts colored correctly — no adjacent districts share a color!\n")

    # Color usage stats
    from collections import Counter
    usage = Counter(solution.values())
    print("  Color usage statistics:")
    for color, count in sorted(usage.items()):
        print(f"    {color}: {count} districts")


# ─────────────────────────────────────────────
# Entry point
# ─────────────────────────────────────────────
if __name__ == "__main__":
    solve("telangana_data.json")
