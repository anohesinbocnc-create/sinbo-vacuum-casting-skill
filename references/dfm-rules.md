# Sinbo Precision — Vacuum Casting DFM Rule Book

Rule IDs `VC-01` … `VC-14`. Shop defaults for vacuum casting (RTV silicone mold +
polyurethane resin). Confirm resin-specific data (hardness, cure, shrinkage) with the
caster.

**Severity scale:** `BLOCKER` = cannot cast / no master / silicone trapped ·
`WARNING` = warp, underfill, mold life risk, tolerance · `NOTE` = suggestion.

---

### VC-01 — Master model

- A **master** is required: SLA (standard), CNC (for fit-critical), or FDM/3D print.
- The master **defines** the part: surface finish, texture, colour (dyed resin) and
  dimensional look.
- Support scars / layer lines on visible faces → polish the master or accept them.
- For fit-critical features (bores, threads) use a **CNC master** — SLA masters are
  ±0.1–0.2 mm.
- **Fix:** polish the master; use CNC for critical features.

### VC-02 — Silicone mold life

- One silicone mold typically produces **1–50 pcs** (20 typical); mold life depends
  on geometry, undercuts and resin.
- More pcs → more molds (or a steel mold if volume justifies it).
- **Fix:** order the mold count up front; don't expect one mold to survive 100 pcs.

### VC-03 — Wall thickness

| Resin type | Typical wall (mm) | Range |
|---|---|---|
| PU rigid | 2.0 | 1.0–4.0 |
| PU flexible | 2.5 | 1.5–5.0 |
| PU transparent | 2.0 | 1.0–4.0 |
| PU high-temp | 2.5 | 1.5–5.0 |

- Walls below ~1 mm may not fill; thick walls trap air, cure slowly and warp.
- Keep wall variation ≤ 25 %.
- **Fix:** thicken to datasheet range; add ribs instead of thick sections.

### VC-04 — Draft angle

- ≥ **1°** draft per side helps the silicone demould (silicone grips).
- Undercuts are OK (silicone flexes) but add draft where possible.
- **Fix:** add 1–2° draft; keep deep draws short.

### VC-05 — Undercuts

- Vacuum casting **tolerates undercuts** (silicone is flexible) — but each undercut
  thickens the mold locally and shortens mold life.
- Deep undercuts need a flexible mold design / cut line.
- **Fix:** count undercuts; keep them shallow; or split the mold.

### VC-06 — Shrinkage

- PU shrinkage is **0.1–0.3 %** (varies by resin and cure).
- A 100 mm dimension at 0.2 % → 0.2 mm shrink → compensate in the master or accept ±0.2.
- **Fix:** compensate critical dims in the master; state the resin's shrink.

### VC-07 — Resin selection

| Need | Resin family |
|---|---|
| Rigid housing / look like ABS/PP | PU rigid (ABS-like, PP-like) |
| Flexible / soft-touch | PU flexible (Shore A 30–90) |
| Transparent / clear | PU transparent (PMMA-like) |
| High temperature | PU high-temp (HDT ~100–140 °C) |
| Flame-retardant | FR PU (UL94 V-0) |

- Match resin to the function: hardness (Shore D / A), temperature, colour, flex.
- **Fix:** pick per datasheet; state hardness and color.

### VC-08 — Surface finish

- As-cast is matte (Ra ~3–6 µm); texture comes from the master.
- Master polish → glossy cast; master texture → textured cast.
- Master support scars → visible on the cast part.
- **Fix:** polish / texture the master before casting.

### VC-09 — Inserts and threads

- Metal inserts can be **cast in** (placed in the master cavity) or **screwed in** after.
- Threads: cast threads are rough — use inserts or tap after casting.
- **Fix:** cast inserts where alignment matters; tap after for precision threads.

### VC-10 — Part size limits

- Typical vacuum casting machine: **≤ 600 × 400 × 300 mm** (varies).
- Very large parts: multiple molds / split casting.
- **Fix:** confirm machine envelope; split large parts.

### VC-11 — Cure and demould

- Demould after the resin reaches handling strength (minutes to hours).
- Post-cure (oven) improves dimensional stability and mechanical properties.
- Thick sections cure slowly → longer cycle.
- **Fix:** follow resin datasheet cure schedule; post-cure for stability.

### VC-12 — Quantity

- Sweet spot: **1–50 pcs**.
- 50–5,000 pcs: rapid tooling / soft tooling.
- > 5,000 pcs: steel injection molding.
- **Fix:** compare vacuum casting vs rapid tooling vs injection molding at the volume.

### VC-13 — Color and appearance

- Resin is dyed / pigmented before casting — batch colour matches need a sample.
- Transparent resins show bubbles / flow marks → degas the resin.
- **Fix:** approve a colour sample; degas if transparent.

### VC-14 — Cost notes

Vacuum casting cost = **master** + **mold** + **resin** + **labour**:

1. Master: SLA / CNC (one-off).
2. Silicone mold: per mold; 1–50 pcs.
3. Resin: per part weight; material cost.
4. Labour: mold making + casting + finishing.
5. Quantity: no steel tooling; low NRE.

**When vacuum casting wins:** 1–50 pcs, need look/feel of production plastic, fast
turnaround, multi-color or soft parts.
**When it loses:** > 50 pcs (mold life), tight tolerance, high volume.

> AI生成
