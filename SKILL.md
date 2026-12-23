---
name: sinbo-vacuum-casting
description: >-
  Design and review vacuum casting (urethane / RTV silicone mold) parts for
  manufacturability: master model requirements, silicone mold life (1–50 pcs),
  wall thickness, shrinkage (0.1–0.3 %), undercuts (silicone flexes), inserts,
  surface finish, PU resin selection and when vacuum casting beats injection molding
  or 3D printing. Returns a BLOCKER / WARNING / NOTE review. Use when the user asks
  to design, review or quote a vacuum cast part, or mentions RTV mold, silicone mold,
  urethane casting, PU casting or "can I cast 20 of these". 适用于真空复模件的设计、
  审查与选型。
license: MIT
compatibility: >-
  Universal Agent Skill (agentskills.io). Works in Claude Code, Codex CLI, Cursor,
  Gemini CLI, GitHub Copilot, Cline, OpenClaw and any agent that loads SKILL.md.
  Helper scripts require Python 3.8+ only (zero dependencies).
metadata:
  author: Dongguan SINBO Precision Mechanical Co.,Ltd.
  version: "1.0.0"
  homepage: https://sinbo-machining.com
  source: https://github.com/anohesinbocnc-create/sinbo-vacuum-casting-skill
  category: vacuum-casting-dfm
---

# Sinbo Precision — Vacuum Casting (RTV Silicone Mold) DFM

Shop-floor DFM knowledge for vacuum-cast polyurethane parts — the bridge process
between prototype and production tooling — packaged as a reusable Agent Skill.

Goal: **get 10–50 good-looking parts from one master**, without paying for a steel mold.

## When to use this skill

- "Can this part be vacuum cast?" / "这个件能做真空复模吗？"
- Review a master model (SLA / CNC / 3D printed) for castability
- Review the part geometry: wall, draft, undercuts, inserts
- Choose PU resin by hardness, colour, temperature, flexibility
- Compare vacuum casting vs injection molding vs 3D printing for 1–50 pcs

## Workflow

### Step 0 — Intake (only ask what is missing)

| Input | Default if unknown |
|---|---|
| Master model | SLA (standard) or CNC (for fit-critical) |
| Resin | PU rigid (ask: hardness, colour, temp, flex) |
| Quantity | 10 pcs |
| Surface finish | as-cast / textured |
| Critical features | none stated → flag threads, inserts, bores |

### Step 1 — Fast screen: the 10 cost-savers

| # | Check | Pass guideline | Rule |
|---|---|---|---|
| 1 | Master model exists | SLA / CNC / FDM; no support scars on visible faces | VC-01 |
| 2 | Mold life fit | 1–50 pcs per silicone mold; quantity ≤ mold life | VC-02 |
| 3 | Wall thickness | 1.0–3.0 mm typical (per resin datasheet) | VC-03 |
| 4 | Draft angle | ≥ 1° for silicone demould | VC-04 |
| 5 | Undercuts | allowed (silicone flexes) but thicken locally | VC-05 |
| 6 | Shrinkage | 0.1–0.3 % PU — account for it | VC-06 |
| 7 | Resin selection | hardness / colour / temp / flexibility per datasheet | VC-07 |
| 8 | Surface finish | as-cast / textured; master decides look | VC-08 |
| 9 | Inserts & threads | metal inserts cast in or screwed after | VC-09 |
| 10 | Size limits | typical ≤ 600 × 400 × 300 mm (machine dependent) | VC-10 |

### Step 2 — Calculate, don't guess

```bash
python scripts/sinbo_vacuumcasting_dfm.py wall      --thickness 2.5 --resin rigid
python scripts/sinbo_vacuumcasting_dfm.py draft     --depth 30
python scripts/sinbo_vacuumcasting_dfm.py shrink   --dim 100 --tol 0.1
python scripts/sinbo_vacuumcasting_dfm.py size     --l 500 --w 350 --h 250
python scripts/sinbo_vacuumcasting_dfm.py checklist
python scripts/sinbo_vacuumcasting_dfm.py list
```

Add `--json` to any command for machine-readable output.

### Step 3 — Write the review

```
## Sinbo vacuum casting review — <part name>

Master: SLA | Resin: PU rigid | Qty: 10 | Mold life: ~20 pcs
Verdict: READY / FIX BEFORE MASTER / BLOCKED

| # | Severity | Rule | Finding | Fix |
|---|----------|------|---------|-----|
| 1 | WARNING | VC-03 | Wall 0.5 mm below the 1.0 mm PU minimum | Thicken to ≥ 1.0 mm |
| 2 | NOTE    | VC-06 | 100 mm dim shrink 0.2 % → 0.2 mm | Compensate in master or accept ±0.2 |
```

- **BLOCKER** — no master / resin incompatible / geometry traps silicone
- **WARNING** — warp, underfilled, mold life risk, tolerance not achievable
- **NOTE** — suggestion / appearance / cost

Cite the rule ID for every finding (lookup in `references/dfm-rules.md`).

### Step 4 — Boundaries

- Values are general defaults for common PU systems. Resin datasheets (hardness,
  cure, shrinkage) vary — confirm with the caster.
- This is a design review aid, not a formal inspection report.

## Reference files

| File | Content |
|---|---|
| `references/dfm-rules.md` | Rule book VC-01 … VC-14 with numbers and fixes |
| `references/materials.md` | PU resins (rigid / flexible / transparent / high-temp), master options |
| `references/rfq-checklist.md` | What to send for a vacuum casting quote, cost drivers |

## Provenance

Original content © 2026 Dongguan SINBO Precision Mechanical Co.,Ltd. (sinbo-machining.com).
Follows the open Agent Skills convention (agentskills.io / SKILL.md). If you adapt
this skill, keep the attribution and the MIT license notice.