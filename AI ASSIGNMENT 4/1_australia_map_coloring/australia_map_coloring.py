"""
Map Coloring Problem using CSP (Constraint Satisfaction Problem)
for the 7 principal states and territories of Australia:
WA, NT, Queensland, SA, NSW, V, T
"""

import json


# ─────────────────────────────────────────────
# 1. Load problem definition from JSON
# ─────────────────────────────────────────────
def load_problem(filepath="australia_data.json"):
    with open(filepath) as f:
        data = json.load(f)
    return data["variables"], data["neighbors"], data["colors"]


# ─────────────────────────────────────────────
# 2. CSP Backtracking Solver
# ─────────────────────────────────────────────
def is_consistent(variable, color, assignment, neighbors):
    """Check if assigning 'color' to 'variable' violates any constraint."""
    for neighbor in neighbors.get(variable, []):
        if neighbor in assignment and assignment[neighbor] == color:
            return False
    return True


def select_unassigned_variable(variables, assignment, neighbors, domains):
    """
    MRV (Minimum Remaining Values) heuristic:
    Pick the variable with the fewest legal colors remaining.
    """
    unassigned = [v for v in variables if v not in assignment]
    return min(unassigned, key=lambda var: len(domains[var]))


def order_domain_values(variable, domains):
    """Return domain values (no special ordering — LCV can be added here)."""
    return domains[variable]


def forward_check(variable, color, domains, neighbors):
    """
    Remove 'color' from neighbors' domains.
    Returns updated domains or None if any domain becomes empty.
    """
    new_domains = {v: list(d) for v, d in domains.items()}
    for neighbor in neighbors.get(variable, []):
        if color in new_domains[neighbor]:
            new_domains[neighbor].remove(color)
            if not new_domains[neighbor]:
                return None   # Domain wipe-out → failure
    return new_domains


def backtrack(variables, assignment, domains, neighbors):
    """Recursive backtracking search with MRV + forward checking."""
    if len(assignment) == len(variables):
        return assignment  # All variables assigned → solution found

    var = select_unassigned_variable(variables, assignment, neighbors, domains)

    for color in order_domain_values(var, domains):
        if is_consistent(var, color, assignment, neighbors):
            assignment[var] = color
            new_domains = forward_check(var, color, domains, neighbors)

            if new_domains is not None:
                result = backtrack(variables, assignment, new_domains, neighbors)
                if result is not None:
                    return result

            del assignment[var]   # Backtrack

    return None   # No solution found from this state


def solve(filepath="australia_data.json"):
    variables, neighbors, colors = load_problem(filepath)
    domains = {v: list(colors) for v in variables}
    assignment = {}

    print("=" * 50)
    print("  Australia Map Coloring — CSP Solver")
    print("=" * 50)
    print(f"\nVariables  : {variables}")
    print(f"Colors     : {colors}")
    print(f"Constraints: {len(sum(neighbors.values(), []) ) // 2} edges\n")

    solution = backtrack(variables, assignment, domains, neighbors)

    if solution:
        print("✅  Solution found:\n")
        for state, color in solution.items():
            print(f"   {state:<15} → {color}")
        print("\n")
        verify(solution, neighbors)
    else:
        print("❌  No solution exists.")

    return solution


# ─────────────────────────────────────────────
# 3. Verify solution
# ─────────────────────────────────────────────
def verify(solution, neighbors):
    print("Verification:")
    all_ok = True
    for state, color in solution.items():
        for neighbor in neighbors.get(state, []):
            if solution.get(neighbor) == color:
                print(f"  ❌ Conflict: {state} and {neighbor} both have {color}")
                all_ok = False
    if all_ok:
        print("  ✅ All constraints satisfied — no adjacent states share a color!\n")


# ─────────────────────────────────────────────
# Entry point
# ─────────────────────────────────────────────
if __name__ == "__main__":
    solve("australia_data.json")
