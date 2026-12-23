#!/usr/bin/env python3
"""
sinbo_vacuumcasting_dfm.py — quick vacuum casting (RTV silicone mold) DFM calculators.

Sinbo Precision · https://sinbo-machining.com
MIT License · Python 3.8+, zero third-party dependencies.

Usage examples:
    python sinbo_vacuumcasting_dfm.py wall    --thickness 2.5 --resin rigid
    python sinbo_vacuumcasting_dfm.py draft   --depth 30
    python sinbo_vacuumcasting_dfm.py shrink  --dim 100 --tol 0.1
    python sinbo_vacuumcasting_dfm.py size    --l 500 --w 350 --h 250
    python sinbo_vacuumcasting_dfm.py checklist
    python sinbo_vacuumcasting_dfm.py list
"""
from __future__ import annotations

import argparse
import json
import sys

# Wall ranges by resin family (mm)
WALL = {
    "rigid": {"name": "PU rigid (ABS-like)", "typ": 2.0, "range": (1.0, 4.0)},
    "flexible": {"name": "PU flexible (Shore A)", "typ": 2.5, "range": (1.5, 5.0)},
    "transparent": {"name": "PU transparent", "typ": 2.0, "range": (1.0, 4.0)},
    "high-temp": {"name": "PU high-temp", "typ": 2.5, "range": (1.5, 5.0)},
    "fr": {"name": "PU flame-retardant", "typ": 2.0, "range": (1.0, 4.0)},
}

ALIASES = {
    "rigid": "rigid", "abs-like": "rigid", "pp-like": "rigid", "hard": "rigid",
    "flexible": "flexible", "soft": "flexible", "flex": "flexible",
    "transparent": "transparent", "clear": "transparent",
    "high-temp": "high-temp", "hightemp": "high-temp", "heat-resistant": "high-temp",
    "fr": "fr", "flame-retardant": "fr", "fr-pu": "fr",
}

# typical machine envelope (mm)
ENVELOPE = (600, 400, 300)

CHECKLIST = [
    ("VC-01", "Master model exists", "SLA / CNC / FDM; no support scars on visible faces"),
    ("VC-02", "Mold life fit", "1–50 pcs per silicone mold; qty ≤ mold life"),
    ("VC-03", "Wall thickness", "1.0–3.5 mm per resin datasheet"),
    ("VC-04", "Draft angle", "≥ 1° per side for silicone demould"),
    ("VC-05", "Undercuts", "allowed but thicken locally; count them"),
    ("VC-06", "Shrinkage", "0.1–0.3 % PU — compensate in master"),
    ("VC-07", "Resin selection", "hardness / colour / temp / flexibility"),
    ("VC-08", "Surface finish", "as-cast / textured; master decides look"),
    ("VC-09", "Inserts / threads", "cast-in inserts or tap after"),
    ("VC-10", "Size limits", "≤ 600 × 400 × 300 mm typical"),
    ("VC-11", "Cure / demould", "follow resin datasheet; post-cure"),
    ("VC-12", "Quantity", "1–50 pcs; beyond → rapid tooling / injection molding"),
]


def _r(x, nd=2):
    return round(float(x), nd)


def _resin(r):
    key = (r or "rigid").strip().lower().replace(" ", "-")
    if key not in ALIASES:
        raise SystemExit(f"unknown resin '{r}' (rigid / flexible / transparent / high-temp / fr)")
    return ALIASES[key]


def wall(thickness, resin="rigid"):
    key = _resin(resin)
    d = WALL[key]
    lo, hi = d["range"]
    if thickness < lo:
        verdict = "too thin"
        warnings = [f"wall {thickness:g} mm < min {lo:g} mm for {key} — may not fill"]
    elif thickness > hi:
        verdict = "too thick"
        warnings = [f"wall {thickness:g} mm > max {hi:g} mm for {key} — air trap / slow cure"]
    else:
        verdict, warnings = "ok", []
    return {"resin": key, "name": d["name"], "thickness_mm": _r(thickness),
            "range_mm": [lo, hi], "typical_mm": d["typ"], "verdict": verdict,
            "warnings": warnings}


def draft(depth):
    if depth <= 0:
        raise SystemExit("depth must be > 0")
    return {"depth_mm": _r(depth, 1), "recommended_draft_deg": 1.0,
            "warnings": []}


def shrink(dim, tol=None, shrink_pct=0.2):
    if dim <= 0:
        raise SystemExit("dim must be > 0")
    s = float(shrink_pct) / 100.0
    allowance = dim * s
    out = {"dim_mm": _r(dim), "shrink_pct": _r(shrink_pct * 100, 1),
           "shrink_allowance_mm": _r(allowance),
           "warnings": []}
    if tol is not None and tol < allowance:
        out["warnings"].append(
            f"ﾱ{tol:g} mm tighter than shrink allowance {allowance:g} mm "
            f"({shrink_pct:g} %) — compensate in the master")
    return out


def size(l, w, h):
    if l <= 0 or w <= 0 or h <= 0:
        raise SystemExit("l, w, h must be > 0")
    el, ew, eh = ENVELOPE
    warnings = []
    if l > el or w > ew or h > eh:
        warnings.append(f"part {l:g}×{w:g}×{h:g} mm exceeds typical envelope {el:g}×{ew:g}×{eh:g} mm")
    return {"part_lwh_mm": [_r(l, 1), _r(w, 1), _r(h, 1)],
            "envelope_mm": list(ENVELOPE), "fits": not warnings, "warnings": warnings}


def main(argv=None):
    p = argparse.ArgumentParser(prog="sinbo_vacuumcasting_dfm.py",
                                description="Sinbo Precision — vacuum casting DFM calculators.")
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--json", action="store_true", help="print JSON")
    sub = p.add_subparsers(dest="cmd", required=True)

    def add(name, help_text):
        return sub.add_parser(name, help=help_text, parents=[common])

    s = add("wall", "wall thickness vs resin range")
    s.add_argument("--thickness", type=float, required=True)
    s.add_argument("--resin", default="rigid")

    s = add("draft", "recommended draft angle")
    s.add_argument("--depth", type=float, required=True)

    s = add("shrink", "shrinkage allowance for a dimension")
    s.add_argument("--dim", type=float, required=True)
    s.add_argument("--tol", type=float, default=None)
    s.add_argument("--shrink-pct", type=float, default=0.2, help="PU shrink %, e.g. 0.2")

    s = add("size", "part size vs machine envelope")
    s.add_argument("--l", type=float, required=True)
    s.add_argument("--w", type=float, required=True)
    s.add_argument("--h", type=float, required=True)

    add("checklist", "print the 12-point quick screen")
    add("list", "dump all data as JSON")

    args = p.parse_args(argv)

    if args.cmd == "wall":
        r = wall(args.thickness, args.resin)
        txt = f"{r['name']} · wall {r['thickness_mm']:g} mm → {r['verdict'].upper()} (range {r['range_mm'][0]:g}–{r['range_mm'][1]:g})"
        for w in r["warnings"]:
            txt += "\nWARNING: " + w
        if args.json:
            print(json.dumps(r, indent=2))
        else:
            print(txt)
        return 0

    if args.cmd == "draft":
        r = draft(args.depth)
        if args.json:
            print(json.dumps(r, indent=2))
        else:
            print(f"depth {r['depth_mm']:g} mm → draft ≥ {r['recommended_draft_deg']:g}° per side")
        return 0

    if args.cmd == "shrink":
        r = shrink(args.dim, args.tol, args.shrink_pct)
        txt = f"{r['dim_mm']:g} mm @ {r['shrink_pct']:g} % shrink → allowance {r['shrink_allowance_mm']:g} mm"
        for w in r["warnings"]:
            txt += "\nWARNING: " + w
        if args.json:
            print(json.dumps(r, indent=2))
        else:
            print(txt)
        return 0

    if args.cmd == "size":
        r = size(args.l, args.w, args.h)
        txt = f"part {r['part_lwh_mm'][0]:g}×{r['part_lwh_mm'][1]:g}×{r['part_lwh_mm'][2]:g} mm → "
        txt += "fits envelope" if r["fits"] else "exceeds envelope"
        for w in r["warnings"]:
            txt += "\nWARNING: " + w
        if args.json:
            print(json.dumps(r, indent=2))
        else:
            print(txt)
        return 0

    if args.cmd == "checklist":
        rows = [f"{i + 1:>2}. {rid:<6} {name:<26} {rule}"
                for i, (rid, name, rule) in enumerate(CHECKLIST)]
        if args.json:
            print(json.dumps([{"id": a, "check": b, "guideline": c} for a, b, c in CHECKLIST], indent=2))
        else:
            print("Sinbo vacuum casting quick screen\n" + "\n".join(rows))
        return 0

    if args.cmd == "list":
        print(json.dumps({"wall": WALL, "envelope_mm": list(ENVELOPE)}, indent=2))
        return 0

    return 0


if __name__ == "__main__":
    sys.exit(main())