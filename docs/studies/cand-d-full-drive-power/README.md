# Take 97 — Full Actual-Mass (137.57 g) Drive-Ratio & G4 Simultaneous Peak-Power Closure (Exploratory)

**Status:** `exploratory` only. Not Gate 1 evidence; no declaration, criterion, or official result modified. Official run 12 remains the latest official result.

## Summary (`drives97.py` → `drives97.json`)

At the true **`137.57 g` (`W = 1.3491 N`)** packaged Kin mass:

1. **Main M18 sleeve drive:** Scaling Take 85 conservatively by `1.965×` and doubling external/planetary ratio (`2×`) keeps all three load cases inside `23.96 N·mm` (**17.44** service / **21.80** table / **17.83** fault `N·mm`).
2. **Selector drive:** Raising external/planetary ratio from `7.5:1` to **`15:1`** keeps all three friction models inside `23.96 N·mm` (**13.24** rolling / **17.41** plain / **19.28** all-mesh `N·mm`).
3. **Ejector drive (Take 96):** Raising reduction to **`10:1`** gives **22.06 N·mm** (`M3×0.35`) / **21.85 N·mm** (`M3×0.25`) `≤ 23.96 N·mm`.
4. **Yaw drive (`102:9 = 11.33:1`):** Delivers **217.24 N·mm** at `80%` efficiency vs **11.14 N·mm** tabletop yaw and **51.27 N·mm** full 1-unit cantilever lift (**4.24×** cantilever margin).
5. **G4 simultaneous peak-power budget (no exclusivity credit):** 5 × `0615/06-1` motors at peak (`13,050 mW`) + electronics/sensors (`1,200 mW`) = **14,250 mW** vs single `1S 240 mAh 30C` LiPo continuous discharge **26,640 mW** (**1.87×** margin — passes G4).

## Deterministic Replay

```bash
bash reproduce97.sh
```
