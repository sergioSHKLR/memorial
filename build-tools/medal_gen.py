#!/usr/bin/env python3
"""
Medal generator with rounded drape corners.
"""
from dataclasses import dataclass
from typing import Tuple

TEMPLATE_GOLD = "#C29200"
STROKE_OUTER = 3.0
STROKE_INNER = 1.5

@dataclass(frozen=True)
class Stripe:
    units: float
    color: str

@dataclass(frozen=True)
class MedalSpec:
    medal_id: str
    stripes: Tuple[Stripe, ...]
    total_units: float = 44.0
    planchet_fill: str = TEMPLATE_GOLD

def _fmt(val):
    rounded = round(val, 2)
    return str(int(rounded)) if rounded.is_integer() else f"{rounded:.2f}".rstrip("0").rstrip(".")

def render_stripes(stripes, total_units, x_start=35.0, total_width=150.0, height=164.0):
    stripe_list = list(stripes)
    scale = total_width / total_units
    cursor_x = x_start
    rects = []
    for idx, stripe in enumerate(stripe_list):
        w = stripe.units * scale
        if idx == len(stripe_list) - 1:
            w = (x_start + total_width) - cursor_x
        rects.append(f'      <rect x="{_fmt(cursor_x)}" y="10" width="{_fmt(w)}" height="{_fmt(height)}" fill="{stripe.color}" />')
        cursor_x += w
    return "\n".join(rects)

def build_medal(spec):
    stripes = render_stripes(spec.stripes, spec.total_units)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 220 422" width="220" height="422">
  <defs>
    <clipPath id="drape-clip">
      <path d="M35,10 L185,10 L185,130 Q174,152 124,172 Q110,176 96,172 Q46,152 35,130 Z" />
    </clipPath>
  </defs>
  <g id="suspension-ring">
    <circle cx="110" cy="176" r="20" fill="none" stroke="#000000" stroke-width="10" />
    <circle cx="110" cy="176" r="20" fill="none" stroke="{TEMPLATE_GOLD}" stroke-width="4" />
  </g>
  <g id="{spec.medal_id}-ribbon">
    <g clip-path="url(#drape-clip)">
{stripes}
    </g>
    <path d="M35,10 L185,10 L185,130 Q174,152 124,172 Q110,176 96,172 Q46,152 35,130 Z" fill="none" stroke="#000000" stroke-width="3" stroke-linejoin="round" />
  </g>
  <g id="suspension-stud" transform="translate(0, -6)">
    <path d="M 103,196 A 7,7 0 0,1 117,196 L 117,212 L 110,217 L 103,212 Z" fill="{TEMPLATE_GOLD}" stroke="#000000" stroke-width="3" stroke-linejoin="round" />
  </g>
  <g id="{spec.medal_id}-planchet">
    <circle cx="110" cy="290" r="88" fill="{spec.planchet_fill}" stroke="#000000" stroke-width="3" />
    <circle cx="110" cy="290" r="83" fill="none" stroke="#000000" stroke-width="1.5" />
  </g>
</svg>'''

# Specs
NDSM = MedalSpec("ndsm", (
    Stripe(14, "#BA0C2F"), Stripe(1, "#FFFFFF"), Stripe(1, "#012169"),
    Stripe(1, "#FFFFFF"), Stripe(1, "#BA0C2F"), Stripe(8, "#FFCD00"),
    Stripe(1, "#BA0C2F"), Stripe(1, "#FFFFFF"), Stripe(1, "#012169"),
    Stripe(1, "#FFFFFF"), Stripe(14, "#BA0C2F"),
))

VSM = MedalSpec("vsm", (
    Stripe(3, "#006400"), Stripe(6, "#FFCC00"), Stripe(3, "#CC0000"),
    Stripe(20, "#FFCC00"), Stripe(3, "#CC0000"), Stripe(6, "#FFCC00"),
    Stripe(3, "#006400"),
))

KSM = MedalSpec("ksm", (
    Stripe(6, "#FFFFFF"), Stripe(32, "#0033A0"), Stripe(6, "#FFFFFF"),
))

if __name__ == "__main__":
    for spec in [NDSM, VSM, KSM]:
        svg = build_medal(spec)
        path = f"/tmp/memorial/{spec.medal_id}_medal.svg"
        with open(path, "w") as f:
            f.write(svg)
        print(f"Wrote {path}")
