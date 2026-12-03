#!/usr/bin/env python3
"""Draw the visual recipe gallery (examples/gallery.svg + gallery-dark.svg)
and render the hand-drawn examples, using the kit's own helpers and the
sample brand in kit/brand.json.

    python examples/make_gallery.py
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.join(os.path.dirname(HERE), "kit")
sys.path.insert(0, os.path.join(KIT, "scripts"))

import theme  # noqa: E402
from svgkit import (ICONS, blob, esc, frame, icon, paper, pill, sparkle,  # noqa: E402
                    svg_open, window_chrome)


def tile(x, y, w, h, title, body):
    return (f'<g><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{{{{c:surface}}}}" stroke="{{{{c:line}}}}"/>'
            f'<text x="{x + 16}" y="{y + 26}" font-size="10.5" font-weight="700" letter-spacing="2" fill="{{{{c:accent}}}}">{esc(title.upper())}</text>'
            f'<g transform="translate({x} {y})">{body}</g></g>')


def gallery():
    W = 1000
    t = []
    # row 1
    t.append(tile(30, 30, 300, 200, "blob()", blob(110, 120, 52, 0, "accent_wash", "drift")
                  + blob(200, 130, 40, 3, "accent_soft", "drift2", .7)
                  + '<text x="150" y="186" font-size="10" text-anchor="middle" fill="{{c:ink3}}">smooth curves through midpoints</text>'))
    wave = "".join(f'<path d="M{150 + dx} 40 C{110 + dx} 80 {150 + dx} 110 {175 + dx} 130 C{215 + dx} 160 {170 + dx} 180 {150 + dx} 200 H300 V40Z" fill="{f}"/>'
                   for dx, f in ((-24, "{{c:accent_wash}}"), (-12, "url(#ribbonG)"), (-4, "{{c:surface}}"), (0, "url(#nightG)")))
    t.append(tile(350, 30, 300, 200, "wave band", f'<g clip-path="url(#tileclip)">{wave}</g>'
                  '<text x="20" y="186" font-size="10" fill="{{c:ink3}}">4 offset copies = depth</text>'))
    mono = ('<circle cx="150" cy="112" r="62" fill="none" stroke="{{c:accent_soft}}" stroke-dasharray="3 7"/>'
            '<g class="spin" style="transform-origin:150px 112px"><circle cx="212" cy="112" r="5" fill="{{c:accent}}"/></g>'
            '<circle cx="150" cy="112" r="44" fill="{{c:night2}}" stroke="{{c:glow}}" stroke-width="1.5"/>'
            '<text x="150" y="126" text-anchor="middle" font-size="38" font-weight="700" fill="{{c:on_night}}">AM</text>'
            + sparkle(70, 70, 7, "accent") + sparkle(236, 168, 9, "tertiary", "twinkle", 1))
    t.append(tile(670, 30, 300, 200, "monogram + orbit", mono))
    # row 2
    chips = ""
    x = 18
    for i, label in enumerate(("React", "Figma", "Go")):
        p, w = pill(0, 0, label, 12.5, dot=("accent", "secondary", "tertiary")[i])
        chips += f'<g class="pop" style="animation-delay:{i * .15}s"><g transform="translate({x:.0f} 60)">{p}</g></g>'
        x += w + 8
    chips += pill(18, 110, "avamoreno.dev", 12.5)[0] + pill(150, 110, "Lisbon, PT", 12.5, dot="live")[0]
    t.append(tile(30, 250, 300, 180, "pill()", chips + '<text x="18" y="166" font-size="10" fill="{{c:ink3}}">height 30 · radius 15 · padding 14</text>'))
    t.append(tile(350, 250, 300, 180, "window_chrome()", window_chrome(18, 44, 264, 118, "ava / toolkit", 12)
                  + "".join(f'<rect x="36" y="{96 + i * 16}" width="{180 - i * 40}" height="8" rx="4" fill="{{{{c:line}}}}"/>' for i in range(3))))
    stat = ('<rect x="18" y="50" width="264" height="90" rx="18" fill="{{c:surface}}" stroke="{{c:accent}}" stroke-opacity=".35" stroke-width="1.5"/>'
            '<circle cx="40" cy="76" r="4.5" fill="{{c:accent}}"/><text x="52" y="80" font-size="10" font-weight="600" letter-spacing="2.2" fill="{{c:accent}}">PROFILE VIEWS</text>'
            '<text x="38" y="122" font-size="32" font-weight="700" fill="{{c:ink}}">18.4k</text>'
            '<text x="266" y="122" text-anchor="end" font-size="9" fill="{{c:ink3}}" font-family="{{t:_font.mono}}">312 / 14 DAYS</text>')
    t.append(tile(670, 250, 300, 180, "stat card", stat))
    # row 3: icons
    names = list(ICONS)
    icons = ""
    for i, n in enumerate(names):
        cx, cy = 24 + (i % 12) * 76, 50 + (i // 12) * 74
        color = ("accent", "secondary", "tertiary")[i % 3]
        icons += (f'<circle cx="{cx + 16}" cy="{cy + 16}" r="22" fill="{{{{c:accent_wash}}}}"/>' + icon(n, cx, cy, 32, color, 2.2)
                  + f'<text x="{cx + 16}" y="{cy + 54}" text-anchor="middle" font-size="9.5" fill="{{{{c:ink3}}}}" font-family="{{{{t:_font.mono}}}}">{n}</text>')
    t.append(tile(30, 450, 940, 210, "icon(name, x, y, size, color)", icons))
    # row 4: motion
    motion = ""
    demos = [("rise", '<rect class="rise" x="40" y="60" width="90" height="12" rx="6" fill="{{c:ink}}"/><rect class="rise d2" x="40" y="80" width="130" height="8" rx="4" fill="{{c:line}}"/>'),
             ("grow", '<rect class="grow" style="transform-origin:200px 0" x="200" y="70" width="110" height="8" rx="4" fill="{{c:accent}}"/>'),
             ("draw", '<path class="draw" d="M350 90 C380 40 420 120 450 70 S520 60 540 80" fill="none" stroke="{{c:secondary}}" stroke-width="3" stroke-linecap="round"/>'),
             ("float", '<g class="float"><rect x="580" y="56" width="70" height="40" rx="10" fill="{{c:accent_wash}}" stroke="{{c:accent}}"/></g>'),
             ("twinkle", sparkle(720, 76, 12, "tertiary")),
             ("live", '<circle class="live" cx="840" cy="76" r="8" fill="{{c:live}}"/>')]
    for i, (n, svg) in enumerate(demos):
        motion += svg + f'<text x="{85 + i * 160}" y="134" text-anchor="middle" font-size="10" fill="{{{{c:ink3}}}}" font-family="{{{{t:_font.mono}}}}">.{n}</text>'
    t.append(tile(30, 680, 940, 160, "motion classes", motion))

    H = 870
    defs = (paper(W, H, 24)
            + '<linearGradient id="ribbonG" x1="0" y1="1" x2="1" y2="0"><stop stop-color="{{c:accent_strong}}"/><stop offset="1" stop-color="{{c:glow}}"/></linearGradient>'
            + '<linearGradient id="nightG" x2="1" y2="1"><stop stop-color="{{c:night}}"/><stop offset="1" stop-color="{{c:night2}}"/></linearGradient>'
            + '<clipPath id="tileclip"><rect width="300" height="200" rx="16"/></clipPath>')
    return f"""{svg_open(W, H, "Recipe gallery: blob, wave band, monogram, pill, window chrome, stat card, icons and motion classes", "", defs)}
  <g clip-path="url(#paper-clip)"><rect width="{W}" height="{H}" fill="url(#paper)"/>
  <g font-family="{{{{t:_font.body}}}}">{"".join(t)}</g></g>
  {frame(W, H, 24)}
</svg>"""


def main():
    brand = theme.load_brand(KIT)
    brand["_font"] = theme.fonts(brand)
    out = os.path.join(HERE, "rendered")
    os.makedirs(os.path.join(out, "assets"), exist_ok=True)
    theme.render("gallery", gallery(), brand, out)
    with open(os.path.join(HERE, "hero-terminal.svg"), encoding="utf-8") as f:
        theme.render("hero-terminal", f.read(), brand, out)
    print("written to examples/rendered/assets/")


if __name__ == "__main__":
    main()
