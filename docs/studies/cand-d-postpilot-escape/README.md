# Take 95 — 6D Post-Pilot Dynamic Escape & 3D Mesh Recontact Audit Across Full Table-Load Box (Exploratory)

**Status:** `exploratory` only. Not Gate 1 evidence; no declaration, criterion, or official result modified. Official run 12 remains the latest official result.

## Summary

1. **Pilot-support span clarification (`postpilot95.py` → `postpilot95.json`):**
   - In `head92`, the `guest tri-flat pin` spans `x ∈ [-6.76, +0.73] mm` (retaining `r_max = 4.60 mm` through `x = -6.71 mm`), while the host `pilot` spans `x ∈ [-2.00, 0.00] mm` and the annular ejector pushes the guest to `x_guest = 7.50 mm`.
   - Therefore, at `x_guest = 3.60 mm` the pin is still inside the pilot bore (not in free post-pilot flight). Free post-pilot flight begins only once the pin tail clears the host front plane at `x_guest = 6.76 mm`—still `0.74 mm` before ejector end-of-stroke.
   - A `30–45°` rear chamfer on the pin tail converts lateral lip contact during final exit into **+0.301 to +0.544 N/N** outward `+X` assist at `μ = 0.23`.

2. **6D post-pilot rigid-body escape sweep across all 64 corners of the Take 91 table-load wrench box:**
   - Starting from `x_guest = 6.77 mm` with conservative zero carry-over velocity, `m = 70 g`, `I = 2.52×10⁻⁵ kg·m²`, `F_ring = 27.25 N` (within the `23.21 ≤ 23.96 N·mm` dry ejector rating), and exact 3D Manifold mesh-vs-mesh collision against host `pilot`, `rail-free cage`, `V plate`, and `barrel`:
     - **`μ = 0.00`:** **64 / 64** corners escape cleanly (**0** recontacts, `min_gap = 0.1759 mm`, `max_tilt = 7.19°`).
     - **`μ = 0.23`:** **64 / 64** corners escape cleanly (**0** recontacts, `min_gap = 0.2365 mm`, `max_tilt = 7.19°`).

## Deterministic Replay

```bash
bash reproduce95.sh
```
