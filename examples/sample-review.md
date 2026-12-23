# Example — Sinbo vacuum casting review

**Input prompt:** "Review this vacuum casting part: PU rigid ABS-like, wall 0.5 mm,
100 mm long dimension with ±0.1 mm tolerance, 30 mm deep wall with no draft, part size
700 × 300 × 200 mm, 10 pcs."

**Calculator runs**

```text
$ python3 scripts/sinbo_vacuumcasting_dfm.py wall --thickness 0.5 --resin rigid
PU rigid (ABS-like) · wall 0.5 mm → TOO THIN (range 1–4)
WARNING: wall 0.5 mm < min 1 mm for rigid — may not fill

$ python3 scripts/sinbo_vacuumcasting_dfm.py shrink --dim 100 --tol 0.1
100 mm @ 20 % shrink → allowance 0.2 mm
WARNING: ±0.1 mm tighter than shrink allowance 0.2 mm (0.2 %) — compensate in the master

$ python3 scripts/sinbo_vacuumcasting_dfm.py size --l 700 --w 300 --h 200
part 700×300×200 mm → exceeds envelope
WARNING: part 700×300×200 mm exceeds typical envelope 600×400×300 mm
```

**Output**

## Sinbo vacuum casting review — part

Master: SLA (assumed) | Resin: PU rigid ABS-like | Qty: 10 | Mold life: ~20 pcs
Verdict: **FIX BEFORE MASTER**

| # | Severity | Rule | Finding | Fix |
|---|----------|------|---------|-----|
| 1 | BLOCKER | VC-10 | Part 700 mm exceeds the typical 600 × 400 × 300 mm machine envelope | Split the part or confirm a larger machine |
| 2 | BLOCKER | VC-03 | Wall 0.5 mm below the PU rigid range (1.0–4.0 mm) | Thicken to ≥ 1.0 mm |
| 3 | WARNING | VC-04 | 30 mm deep wall has no draft | Add ≥ 1° draft per side |
| 4 | WARNING | VC-06 | 100 mm dim ±0.1 tighter than shrink allowance 0.2 mm | Compensate in the master or relax to ±0.2 |
| 5 | NOTE | VC-01 | Master not stated | Use SLA for look; CNC for fit-critical features |
| 6 | NOTE | VC-07 | Resin hardness / colour not specified | State Shore D and colour |

**Cost hints:** fixing #1–#2 removes the rejected-build risk; compensating the master
for #4 is cheaper than sorting parts after casting.

> General shop defaults — confirm with the caster and resin datasheet.

> AI生成
