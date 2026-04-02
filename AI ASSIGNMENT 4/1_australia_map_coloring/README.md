# 🗺️ Australia Map Coloring — CSP

## Problem Statement
Color the **7 principal states and territories of Australia** (WA, NT, SA, Queensland, NSW, V, T)
using the minimum number of colors such that **no two adjacent regions share the same color**.

## Files
| File | Description |
|---|---|
| `australia_map_coloring.py` | Main CSP solver |
| `australia_data.json` | Problem definition (variables, neighbors, colors) |
| `README.md` | This file |

## How to Run
```bash
python australia_map_coloring.py
```

## How It Works

### CSP Formulation
| CSP Component | Australia Mapping |
|---|---|
| **Variables** | Each state/territory (WA, NT, SA, …) |
| **Domain** | Available colors (Red, Green, Blue) |
| **Constraints** | Adjacent states must have different colors |

### Algorithm: Backtracking Search
1. **Select an unassigned variable** using the **MRV (Minimum Remaining Values)** heuristic — pick the variable with the fewest legal colors left.
2. **Try each color** in its domain.
3. **Consistency check** — ensure no neighboring state has the same color.
4. **Forward Checking** — after assigning a color, immediately remove that color from all neighbors' domains. If any domain becomes empty, backtrack early.
5. **Backtrack** if no color works for the current variable.

### Adjacency Graph
```
WA ── NT ── Queensland
 \   /  \      /
  SA ────────NSW
   \          /
    V ────────
T  (island — no neighbors)
```

### Key Concepts
- **MRV heuristic** reduces the search space by tackling the hardest variables first.
- **Forward Checking** detects failures early before they propagate.
- **Tasmania (T)** is an island with no land neighbors, so any color works.
- The classic result: Australia can be colored with just **3 colors**.

## Sample Output
```
==================================================
  Australia Map Coloring — CSP Solver
==================================================

Variables  : ['WA', 'NT', 'SA', 'Queensland', 'NSW', 'V', 'T']
Colors     : ['Red', 'Green', 'Blue']
Constraints: 9 edges

✅  Solution found:

   WA              → Red
   NT              → Green
   SA              → Blue
   Queensland      → Red
   NSW             → Green
   V               → Red
   T               → Red

Verification:
  ✅ All constraints satisfied — no adjacent states share a color!
```

## Customization
Edit `australia_data.json` to:
- Add more colors
- Change neighbor relationships
- Test with fewer colors (2 colors → should fail)
