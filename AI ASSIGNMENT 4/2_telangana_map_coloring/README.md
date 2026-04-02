# 🗺️ Telangana Districts Map Coloring — CSP

## Problem Statement
Color the **33 districts of Telangana** using a set of colors such that
**no two geographically adjacent districts share the same color**.

## Files
| File | Description |
|---|---|
| `telangana_map_coloring.py` | Main CSP solver |
| `telangana_data.json` | District list, adjacency graph, and colors |
| `README.md` | This file |

## How to Run
```bash
python telangana_map_coloring.py
```

## How It Works

### CSP Formulation
| CSP Component | Telangana Mapping |
|---|---|
| **Variables** | 33 districts of Telangana |
| **Domain** | 5 custom colors (Crimson, Teal, Gold, Violet, Orange) |
| **Constraints** | Adjacent districts must have different colors |

### Algorithm: Backtracking + MRV + Degree + Forward Checking

1. **MRV (Minimum Remaining Values)**: Always assign the district with the fewest legal colors remaining first — avoids exploring dead ends.
2. **Degree Tie-breaker**: Among districts with the same MRV, pick the one with the most neighbors (most constrained first).
3. **Consistency Check**: Before assigning a color, verify no neighbor already has it.
4. **Forward Checking**: After assigning a color, immediately remove it from all neighbors' domains. If any neighbor's domain becomes empty → backtrack immediately.
5. **Backtracking**: Undo the last assignment and try the next color.

### District Adjacency Summary (key districts)
```
Hyderabad ── Medchal Malkajgiri ── Medak ── Nizamabad
    │                │
Rangareddy ── Sangareddy ── Kamareddy
    │
Mahabubnagar ── Nagarkurnool ── Jogulamba Gadwal
```

## Sample Output
```
============================================================
  Telangana Districts Map Coloring — CSP Solver
============================================================

Total Districts : 33
Colors available: ['Crimson', 'Teal', 'Gold', 'Violet', 'Orange']

✅  Solution found! (nodes explored: 33, backtracks: 0)

Districts grouped by color:

  [Crimson]
    • Adilabad
    • Jangaon
    • Nizamabad
    ...

  [Teal]
    • Hyderabad
    • Jagtial
    ...

Verification:
  ✅ All 33 districts colored correctly — no adjacent districts share a color!

  Color usage statistics:
    Crimson: 8 districts
    Teal   : 7 districts
    Gold   : 7 districts
    Violet : 6 districts
    Orange : 5 districts
```

## Customization
Edit `telangana_data.json` to:
- Reduce colors to 4 (the four-color theorem guarantees it will still work)
- Add newly bifurcated districts and their neighbors
- Adjust any adjacency relationships
