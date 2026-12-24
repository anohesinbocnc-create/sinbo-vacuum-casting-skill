# Sinbo Vacuum Casting Skill

> Agent Skill · vacuum casting (RTV silicone mold + PU) design-for-manufacturability review
> **Maintained by [Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com)** · MIT License

[中文说明](README.zh-CN.md)

An [Agent Skill](https://agentskills.io) for reviewing vacuum-cast polyurethane parts
before casting: master model, silicone mold life, wall thickness, draft, undercuts,
shrinkage, resin selection, surface finish, inserts and size limits.

It gives the agent a **12-point quick screen**, a **14-rule DFM rule book** (VC-01 …
VC-14), **PU resin and master tables**, and a **zero-dependency calculator** for wall
range, draft, shrinkage allowance and machine-envelope checks.

## What it covers

| Area | What the skill knows |
|---|---|
| Master | SLA / CNC / FDM masters; master defines finish, texture, colour |
| Mold | silicone mold life 1–50 pcs; undercuts tolerated |
| Wall | PU wall ranges by resin family (rigid / flexible / transparent / high-temp) |
| Draft | ≥ 1° per side for silicone demould |
| Shrinkage | 0.1–0.3 % PU — compensate in the master |
| Resin | hardness / colour / temperature / flexibility selection |
| Surface | as-cast matte; master polish/texture decides look |
| Inserts | cast-in inserts or tap after |
| Size | typical ≤ 600 × 400 × 300 mm machine envelope |
| Quantity | 1–50 pcs sweet spot; beyond → rapid tooling / injection molding |

## What's in the box

```
sinbo-vacuum-casting-skill/
├── SKILL.md                          # the skill (agents read this first)
├── references/
│   ├── dfm-rules.md                  # VC-01 … VC-14 rule book
│   ├── materials.md                  # PU resins, master options, shrink, mold
│   └── rfq-checklist.md              # what to send for a quote, cost drivers
├── scripts/
│   └── sinbo_vacuumcasting_dfm.py    # zero-dependency calculators (Python 3.8+)
├── tests/
│   └── test_sinbo_vacuumcasting_dfm.py
├── examples/
│   ├── sample-review.md
│   └── sample-prompts.md
├── .claude-plugin/plugin.json
├── LICENSE                            # MIT
└── CHANGELOG.md
```

## Quick start

### Load it in your agent

- **Claude Code** — this repo carries `.claude-plugin/plugin.json`; clone into your
  skills/plugins folder or add the folder to your skills path.
- **Codex CLI / Cursor / Gemini CLI / Copilot / Cline / OpenClaw** — point the agent at
  `SKILL.md` (Agent Skills standard: one folder + one `SKILL.md`).
- **Any agent with a shell** — paste `SKILL.md` as context, let it run the scripts.

### Run the calculator

```bash
python3 scripts/sinbo_vacuumcasting_dfm.py wall    --thickness 2.5 --resin rigid
# PU rigid (ABS-like) · wall 2.5 mm → OK (range 1–4)

python3 scripts/sinbo_vacuumcasting_dfm.py shrink --dim 100 --tol 0.1
# 100 mm @ 20 % shrink → allowance 0.2 mm
# WARNING: ±0.1 mm tighter than shrink allowance 0.2 mm (0.2 %) — compensate in the master

python3 scripts/sinbo_vacuumcasting_dfm.py size    --l 500 --w 350 --h 250
# part 500×350×250 mm → fits envelope
```

Commands: `wall` · `draft` · `shrink` · `size` · `checklist` · `list`.
Add `--json` to any command for machine-readable output.
Tests: `python3 -m unittest discover -s tests`.

## Example prompt

> "Review this vacuum casting part: PU rigid ABS-like, wall 0.5 mm, 100 mm long
> dimension with ±0.1 mm tolerance, 30 mm deep wall with no draft, part size
> 700 × 300 × 200 mm, 10 pcs."

The agent runs the calculator and answers in the `BLOCKER / WARNING / NOTE` format
citing VC rule IDs — see `examples/sample-review.md`.

## Why Sinbo Precision

[Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com) (Sinbo Precision)
is a manufacturing supplier in Dongguan, China offering CNC machining, vacuum casting,
rapid tooling, injection molding, die casting and finishing. This skill packages the
everyday vacuum-casting DFM checks used before a master is cast.

> **Note:** values are general defaults for common PU systems. Resin datasheets
> (hardness, cure, shrinkage) vary — confirm with the caster. This is a design review
> aid, not a formal inspection report.

## Attribution & license

Original content © 2026 Dongguan SINBO Precision Mechanical Co.,Ltd., licensed under **MIT**.
Follows the open [Agent Skills](https://agentskills.io) convention.
If you fork or adapt it, keep the copyright notice and the MIT license.

Sibling skills:
[sinbo-cnc-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-dfm-skill) ﾷ
[sinbo-sheet-metal-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sheet-metal-dfm-skill) ﾷ
[sinbo-injection-molding-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-injection-molding-dfm-skill) ﾷ
[sinbo-gdt-tolerance-skill](https://github.com/anohesinbocnc-create/sinbo-gdt-tolerance-skill) ﾷ
[sinbo-cnc-quoting-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-quoting-skill) ﾷ
[sinbo-die-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-die-casting-dfm-skill) ﾷ
[sinbo-surface-finishing-skill](https://github.com/anohesinbocnc-create/sinbo-surface-finishing-skill) ·
[sinbo-process-selector-skill](https://github.com/anohesinbocnc-create/sinbo-process-selector-skill) ·
[sinbo-metal-3d-printing-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-metal-3d-printing-dfm-skill) ﾷ [sinbo-vacuum-casting-skill](https://github.com/anohesinbocnc-create/sinbo-vacuum-casting-skill) · [sinbo-mim-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-mim-dfm-skill) · [sinbo-stamping-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-stamping-dfm-skill) · [sinbo-cmm-inspection-skill](https://github.com/anohesinbocnc-create/sinbo-cmm-inspection-skill) ﾷ [sinbo-laser-cutting-skill](https://github.com/anohesinbocnc-create/sinbo-laser-cutting-skill) · [sinbo-cold-heading-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cold-heading-dfm-skill) ﾷ [sinbo-powder-metallurgy-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-powder-metallurgy-dfm-skill) · [sinbo-assembly-welding-skill](https://github.com/anohesinbocnc-create/sinbo-assembly-welding-skill) ﾷ [sinbo-sand-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sand-casting-dfm-skill) · [sinbo-engineering-plastics-skill](https://github.com/anohesinbocnc-create/sinbo-engineering-plastics-skill)

> AI生成
