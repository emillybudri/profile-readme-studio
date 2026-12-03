"""Generators for the static sections: hero, divider, about, stack, pillars, footer.

Each function reads brand.json and returns a master SVG (color tokens only).
A hand-drawn file in assets/src/<name>.svg always wins over the generator,
so you can start from the generated art and then make it fully your own.
"""

from svgkit import (esc, fit_size, frame, icon, initials, paper, pill, sparkle,
                    svg_open, text_width, window_chrome, wrap, blob)

F_DISPLAY = 'font-family="{{t:_font.display}}"'
F_BODY = 'font-family="{{t:_font.body}}"'
F_MONO = 'font-family="{{t:_font.mono}}"'


def _id(brand):
    return brand["identity"]


# ── hero ─────────────────────────────────────────────────────────────────

def hero(brand):
    me, hero_cfg = _id(brand), brand.get("hero", {})
    W, H, BAND = 1000, 340, 46
    name = me["name"]
    role = hero_cfg.get("kicker") or me.get("role", "")
    tagline = hero_cfg.get("tagline") or me.get("tagline", "")
    mono = initials(name, me.get("monogram"))
    keywords = hero_cfg.get("ticker") or [i for g in brand.get("stack", []) for i in g["items"]][:12]

    name_size = fit_size(name, 470, 58, 30, "bold", -1)
    tag_lines = wrap(tagline, 440, 17, max_lines=2)
    label = f"{name} — {role}. {tagline}"

    css = """
      .ticker{animation:ticker 32s linear infinite}
      @keyframes ticker{from{transform:translateX(0)}to{transform:translateX(RUN)}}
      .wave{animation:wave 11s ease-in-out infinite;transform-origin:600px 150px}
      @keyframes wave{0%,100%{transform:translateX(-6px) scaleX(1)}50%{transform:translateX(10px) scaleX(1.04)}}
      .mono-in{animation:mono 1.3s cubic-bezier(.16,1,.3,1) .3s both;transform-origin:805px 148px}
      @keyframes mono{from{opacity:0;transform:scale(.86) rotate(-6deg)}to{opacity:1;transform:scale(1) rotate(0)}}
      .orbit{transform-origin:805px 148px}
"""
    defs = (paper(W, H, 20)
            + '<linearGradient id="night" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{{c:night}}"/>'
              '<stop offset=".65" stop-color="{{c:night2}}"/><stop offset="1" stop-color="{{c:night}}"/></linearGradient>'
            + '<linearGradient id="ribbon" x1="0" y1="1" x2="1" y2="0"><stop stop-color="{{c:accent_strong}}"/>'
              '<stop offset=".55" stop-color="{{c:accent}}"/><stop offset="1" stop-color="{{c:glow}}"/></linearGradient>'
            + '<linearGradient id="band" x1="0" x2="1"><stop stop-color="{{c:night2}}"/>'
              '<stop offset=".5" stop-color="{{c:deep}}"/><stop offset="1" stop-color="{{c:night2}}"/></linearGradient>'
            + '<radialGradient id="mist"><stop stop-color="{{c:accent_soft}}" stop-opacity=".45"/>'
              '<stop offset="1" stop-color="{{c:accent_soft}}" stop-opacity="0"/></radialGradient>'
            + '<radialGradient id="halo"><stop stop-color="{{c:glow}}" stop-opacity=".45"/>'
              '<stop offset="1" stop-color="{{c:glow}}" stop-opacity="0"/></radialGradient>'
            + f'<clipPath id="right"><path d="M590 -40 C520 40 580 90 622 132 C696 206 618 246 586 {H - BAND} H1040 V-40Z"/></clipPath>')

    wave = lambda dx: (f'M{560 + dx} -40 C{490 + dx} 40 {550 + dx} 90 {592 + dx} 132 '
                       f'C{666 + dx} 206 {588 + dx} 246 {556 + dx} {H - BAND} H1040 V-40Z')

    # ticker: one run of keywords, drawn twice so the loop is seamless
    items, x = [], 0
    for kw in keywords:
        items.append(f'<text x="{x:.0f}" y="0">{esc(kw.upper())}</text>')
        x += text_width(kw.upper(), 12, "caps", 2.2) + 22
        items.append(f'<path transform="translate({x:.0f} -4)" d="M0 -5 Q1.4 -1.4 5 0 Q1.4 1.4 0 5 Q-1.4 1.4 -5 0 Q-1.4 -1.4 0 -5Z" fill="{{{{c:glow}}}}"/>')
        x += 22
    run = max(x, W)
    ticker = "".join(items)

    links, lx = [], 40
    for item in hero_cfg.get("chips") or [me.get("website"), "@" + me.get("github", ""), me.get("location")]:
        if not item or item == "@":
            continue
        p, w = pill(lx, 0, item, 12.5, dot="accent" if not links else None)
        links.append(p)
        lx += w + 10

    tag_svg = "".join(f'<text x="40" y="{204 + i * 26}" font-size="17" fill="{{{{c:ink2}}}}">{esc(t)}</text>'
                      for i, t in enumerate(tag_lines))
    pill_y = 204 + len(tag_lines) * 26 + 6

    css = css.replace("RUN", f"-{run:.0f}px")
    return f"""{svg_open(W, H, label, css, defs)}
  <g clip-path="url(#paper-clip)">
    <rect width="{W}" height="{H}" fill="url(#paper)"/>
    <ellipse class="drift2" cx="150" cy="10" rx="210" ry="120" fill="url(#mist)"/>
    {blob(40, 300, 120, 1, "accent_wash", "drift")}
    {blob(120, -20, 90, 3, "accent_wash", "drift2", .8)}
    <g fill="none" stroke="{{{{c:accent_soft}}}}" stroke-width="1" opacity=".7">
      <ellipse class="drift2" cx="80" cy="40" rx="120" ry="96" stroke-dasharray="2 5"/>
      <circle class="float" cx="512" cy="232" r="7"/>
      <circle class="float" style="animation-delay:-3s" cx="470" cy="60" r="4"/>
    </g>
    {sparkle(520, 120, 7, "accent", "twinkle", .5)}

    <g class="wave">
      <path d="{wave(-30)}" fill="{{{{c:accent_wash}}}}"/>
      <path d="{wave(-16)}" fill="url(#ribbon)"/>
      <path d="{wave(-5)}" fill="{{{{c:surface}}}}"/>
      <path d="{wave(0)}" fill="url(#night)"/>
      <path d="{wave(14)}" fill="none" stroke="{{{{c:glow}}}}" stroke-opacity=".55"/>
    </g>

    <g clip-path="url(#right)">
      <ellipse cx="805" cy="148" rx="190" ry="150" fill="url(#halo)"/>
      <g class="orbit spin" fill="none" stroke="{{{{c:glow}}}}" stroke-opacity=".5">
        <circle cx="805" cy="148" r="112" stroke-dasharray="3 9"/>
        <circle cx="917" cy="148" r="5" fill="{{{{c:glow}}}}"/>
      </g>
      <circle cx="805" cy="148" r="84" fill="none" stroke="{{{{c:glow}}}}" stroke-opacity=".35"/>
      <g class="mono-in">
        <circle cx="805" cy="148" r="70" fill="{{{{c:night2}}}}" stroke="{{{{c:glow}}}}" stroke-width="1.5"/>
        <text x="805" y="{148 + fit_size(mono, 100, 58, 30, 'bold') * .35:.0f}" text-anchor="middle" font-size="{fit_size(mono, 100, 58, 30, 'bold')}" font-weight="700" letter-spacing="-1" fill="{{{{c:on_night}}}}" {F_DISPLAY}>{esc(mono)}</text>
      </g>
      {sparkle(700, 70, 6, "glow", "twinkle", 1.2)}
      {sparkle(930, 250, 8, "glow", "twinkle", 2.1)}
      {sparkle(960, 60, 4, "on_night", "twinkle", .3)}
    </g>

    <g {F_BODY}>
      <g class="rise d1">
        <circle class="live" cx="45" cy="78" r="4.5" fill="{{{{c:accent}}}}"/>
        <text x="58" y="82.5" font-size="12" font-weight="600" letter-spacing="3" fill="{{{{c:accent}}}}">{esc(role.upper())}</text>
      </g>
      <text class="rise d2" x="37" y="{88 + name_size}" font-size="{name_size}" font-weight="700" letter-spacing="-1" fill="{{{{c:ink}}}}" {F_DISPLAY}>{esc(name)}</text>
      <rect class="rise d3 grow" style="transform-origin:40px 0" x="40" y="{104 + name_size}" width="86" height="5" rx="2.5" fill="url(#ribbon)"/>
      <g class="rise d4">{tag_svg}</g>
      <g class="rise d5"><g transform="translate(0 {pill_y})">{"".join(links)}</g></g>
    </g>

    <rect y="{H - BAND}" width="{W}" height="{BAND}" fill="url(#band)"/>
    <g class="ticker" font-size="12" font-weight="600" letter-spacing="2.2" fill="{{{{c:on_night}}}}" {F_BODY}>
      <g transform="translate(24 {H - BAND / 2 + 4.5})">{ticker}</g>
      <g transform="translate({24 + run:.0f} {H - BAND / 2 + 4.5})">{ticker}</g>
    </g>
  </g>
  {frame(W, H, 20)}
</svg>"""


# ── divider ──────────────────────────────────────────────────────────────

def divider(brand):
    css = """
      .runner{animation:runner 7s ease-in-out infinite}
      @keyframes runner{0%{transform:translateX(0);opacity:0}10%,90%{opacity:1}100%{transform:translateX(900px);opacity:0}}
"""
    defs = ('<linearGradient id="fade" x1="0" x2="1"><stop stop-color="{{c:accent}}" stop-opacity="0"/>'
            '<stop offset=".5" stop-color="{{c:accent}}" stop-opacity=".55"/>'
            '<stop offset="1" stop-color="{{c:accent}}" stop-opacity="0"/></linearGradient>')
    return f"""{svg_open(1000, 36, "", css, defs).replace(' role="img" aria-label=""', ' aria-hidden="true"').replace('<title></title>', '')}
  <rect x="50" y="17.5" width="900" height="1.2" fill="url(#fade)"/>
  <circle class="runner" cx="50" cy="18" r="2.6" fill="{{{{c:accent}}}}"/>
  <g transform="translate(500 18)">
    <rect x="-7" y="-7" width="14" height="14" rx="3" transform="rotate(45)" fill="{{{{c:bg}}}}" stroke="{{{{c:accent}}}}" stroke-width="1.4"/>
    <circle r="2.4" fill="{{{{c:accent}}}}"/>
  </g>
</svg>"""


# ── about / manifesto ────────────────────────────────────────────────────

def _prototype(x, y):
    """Illustration: a tiny app window with a card, skeleton text and a cursor
    that glides in and clicks the button (ripple)."""
    return f"""
    <g class="float" style="animation-duration:9s">
      {window_chrome(x, y, 380, 236, "", 16)}
      <rect x="{x + 18}" y="{y + 50}" width="70" height="170" rx="10" fill="{{{{c:inset}}}}"/>
      {"".join(f'<rect x="{x + 30}" y="{y + 66 + i * 24}" width="{46 - i * 6}" height="8" rx="4" fill="{{{{c:line}}}}"/>' for i in range(5))}
      <rect x="{x + 104}" y="{y + 50}" width="258" height="96" rx="12" fill="url(#cardArt)"/>
      {blob(x + 320, y + 120, 34, 2, "glow", "drift", .55)}
      {sparkle(x + 140, y + 80, 9, "on_night", "twinkle", .4)}
      <rect x="{x + 104}" y="{y + 160}" width="170" height="10" rx="5" fill="{{{{c:ink}}}}" opacity=".75"/>
      <rect x="{x + 104}" y="{y + 180}" width="220" height="8" rx="4" fill="{{{{c:line}}}}"/>
      <rect x="{x + 104}" y="{y + 196}" width="150" height="8" rx="4" fill="{{{{c:line}}}}"/>
      <rect x="{x + 286}" y="{y + 190}" width="76" height="28" rx="14" fill="{{{{c:accent}}}}"/>
      <text x="{x + 324}" y="{y + 208}" text-anchor="middle" font-size="11" font-weight="700" fill="{{{{c:surface}}}}">GO</text>
      <circle class="ripple" cx="{x + 324}" cy="{y + 204}" r="14" fill="none" stroke="{{{{c:accent}}}}" stroke-width="2"/>
      <g class="cursor"><path transform="translate({x + 336} {y + 206}) scale(.5)" d="M10 6v30l8-7 6 13 6-3-6-12h11L10 6Z" fill="{{{{c:ink}}}}" stroke="{{{{c:surface}}}}" stroke-width="2.5"/></g>
    </g>"""


def about(brand):
    cfg = brand.get("about", {})
    kicker = cfg.get("kicker", "ABOUT")
    headline = cfg.get("headline", "")
    highlight = cfg.get("highlight", "")
    body = cfg.get("body", "")
    chips = cfg.get("chips", [])[:3]

    head_lines = wrap(headline, 470, 30, "bold", 3)
    body_lines = wrap(body, 470, 15, max_lines=5)
    H = max(330, 120 + len(head_lines) * 38 + len(body_lines) * 24 + 40)

    def paint(line):
        if highlight and highlight in line:
            a, b = line.split(highlight, 1)
            return f'{esc(a)}<tspan fill="{{{{c:accent}}}}">{esc(highlight)}</tspan>{esc(b)}'
        return esc(line)

    heads = "".join(f'<text x="64" y="{112 + i * 38}" font-size="30" font-weight="700" letter-spacing="-.6" fill="{{{{c:ink}}}}" {F_DISPLAY}>{paint(t)}</text>'
                    for i, t in enumerate(head_lines))
    by = 112 + len(head_lines) * 38 + 14
    bodies = "".join(f'<text x="64" y="{by + i * 24}" font-size="15" fill="{{{{c:ink2}}}}">{esc(t)}</text>'
                     for i, t in enumerate(body_lines))

    css = """
      .cursor{animation:cursor 6s cubic-bezier(.6,0,.3,1) infinite}
      @keyframes cursor{0%{transform:translate(-160px,-120px);opacity:0}15%{opacity:1}45%,70%{transform:translate(0,0);opacity:1}100%{transform:translate(0,0);opacity:0}}
      .ripple{opacity:0;transform-origin:center;transform-box:fill-box;animation:ripple 6s ease-out infinite}
      @keyframes ripple{0%,44%{opacity:0;transform:scale(.6)}48%{opacity:.9}70%,100%{opacity:0;transform:scale(1.8)}}
"""
    defs = (paper(1000, H, 20)
            + '<linearGradient id="cardArt" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{{c:accent_strong}}"/>'
              '<stop offset=".6" stop-color="{{c:accent}}"/><stop offset="1" stop-color="{{c:secondary}}"/></linearGradient>')

    chip_svg, cx = [], 580
    for i, c in enumerate(chips):
        p, w = pill(0, 0, c, 12, "surface", "line", "ink", ("accent", "secondary", "tertiary")[i])
        pos = ((560, 52), (880, 96), (600, H - 52))[i]
        chip_svg.append(f'<g class="float" style="animation-delay:-{i * 2}s"><g class="pop" style="animation-delay:{.6 + i * .15}s"><g transform="translate({pos[0]} {pos[1]})">{p}</g></g></g>')

    return f"""{svg_open(1000, H, f"{kicker}: {headline} {body}", css, defs)}
  <g clip-path="url(#paper-clip)">
    <rect width="1000" height="{H}" fill="url(#paper)"/>
    {blob(-20, 40, 150, 4, "accent_wash", "drift", .7)}
    <path d="M40 34V{H - 34}" stroke="{{{{c:accent}}}}" stroke-width="3" stroke-linecap="round"/>
    <circle class="drift2" cx="520" cy="44" r="16" fill="none" stroke="{{{{c:accent_soft}}}}" stroke-dasharray="3 4"/>
    <g {F_BODY}>
      <text class="rise d1" x="64" y="62" font-size="12" font-weight="600" letter-spacing="3" fill="{{{{c:accent}}}}">{esc(kicker.upper())}</text>
      <g class="rise d2">{heads}</g>
      <g class="rise d3">{bodies}</g>
      <g class="rise d4">{_prototype(586, (H - 236) / 2)}</g>
      {"".join(chip_svg)}
    </g>
  </g>
  {frame(1000, H, 20)}
</svg>"""


# ── stack ────────────────────────────────────────────────────────────────

def stack(brand):
    groups = brand.get("stack", [])
    me = _id(brand)
    label = "Tools: " + ", ".join(i for g in groups for i in g["items"])
    X0, X1, ROW, CHIP_H = 214, 966, 42, 30
    colors = ("accent", "secondary", "tertiary")

    rows_svg, y, n = [], 70, 0
    for gi, g in enumerate(groups):
        x, line_y, chips = X0, y, []
        for item in g["items"]:
            w = text_width(item, 12.5) + 44
            if x + w > X1:
                x, line_y = X0, line_y + ROW
            p, _ = pill(0, 0, item, 12.5, "surface", "line", "ink", colors[(gi + len(chips)) % 3])
            chips.append(f'<g class="pop" style="animation-delay:{.15 + n * .03:.2f}s"><g transform="translate({x:.0f} {line_y})">{p}</g></g>')
            x += w + 10
            n += 1
        block_h = line_y - y + CHIP_H
        rows_svg.append(
            f'<g class="rise" style="animation-delay:{gi * .08:.2f}s">'
            f'{icon(g.get("icon", "spark"), 36, y + block_h / 2 - 11, 22, colors[gi % 3], 2.2)}'
            f'<text x="68" y="{y + block_h / 2 + 4:.0f}" font-size="11" font-weight="700" letter-spacing="2.2" fill="{{{{c:{colors[gi % 3]}}}}}">{esc(g["group"].upper())}</text>'
            f'</g>' + "".join(chips))
        y = line_y + CHIP_H + 26
        if gi < len(groups) - 1:
            rows_svg.append(f'<path d="M36 {y - 13}H966" stroke="{{{{c:line}}}}" stroke-dasharray="2 5"/>')
    H = y + 14

    return f"""{svg_open(1000, H, label, "", "")}
  {window_chrome(1, 1, 998, H - 2, f"{me.get('github', 'me')} / toolkit", 18, "surface")}
  <path d="M190 50V{H - 18}" stroke="{{{{c:line}}}}"/>
  <g {F_BODY}>{"".join(rows_svg)}</g>
</svg>"""


# ── pillars ──────────────────────────────────────────────────────────────

def pillars(brand):
    items = brand.get("pillars", [])[:3]
    colors = ("accent", "secondary", "tertiary")
    cols = []
    max_lines = 0
    for i, p in enumerate(items):
        lines = wrap(p["text"], 262, 14, max_lines=5)
        max_lines = max(max_lines, len(lines))
        x = 40 + i * 320
        body = "".join(f'<text x="{x}" y="{170 + j * 22}" font-size="14" fill="{{{{c:ink2}}}}">{esc(t)}</text>'
                       for j, t in enumerate(lines))
        c = colors[i]
        cols.append(f"""
    <g class="rise d{i + 1}">
      <circle class="float" style="animation-delay:-{i * 2}s" cx="{x + 26}" cy="56" r="30" fill="{{{{c:accent_wash}}}}"/>
      {icon(p.get("icon", "spark"), x + 6, 36, 40, c, 2.4)}
      <text x="{x + 240}" y="58" text-anchor="end" font-size="13" letter-spacing="2" fill="{{{{c:ink3}}}}" {F_MONO}>{i + 1:02d}</text>
      <rect class="grow" style="transform-origin:{x}px 0;animation-delay:{.4 + i * .15}s" x="{x}" y="104" width="44" height="4" rx="2" fill="{{{{c:{c}}}}}"/>
      <text x="{x}" y="140" font-size="21" font-weight="700" letter-spacing="-.3" fill="{{{{c:ink}}}}" {F_DISPLAY}>{esc(p["title"])}</text>
      {body}
    </g>""")
    H = 170 + max_lines * 22 + 30
    seps = "".join(f'<path d="M{20 + i * 320} 40V{H - 40}" stroke="{{{{c:line}}}}"/>' for i in (1, 2))
    label = "Principles: " + "; ".join(f'{p["title"]} — {p["text"]}' for p in items)
    return f"""{svg_open(1000, H, label, "", "")}
  {seps}
  <g {F_BODY}>{"".join(cols)}</g>
</svg>"""


# ── footer ───────────────────────────────────────────────────────────────

def footer(brand):
    me, cfg = _id(brand), brand.get("footer", {})
    W, H = 1000, 300
    kicker = cfg.get("kicker", "LET'S BUILD SOMETHING")
    headline = cfg.get("headline", "Let's talk?")
    sub = cfg.get("sub", "")
    links = cfg.get("links") or [x for x in (me.get("website"), me.get("linkedin"), me.get("email")) if x]

    head_lines = wrap(headline, 760, 36, "bold", 2)
    hs = "".join(f'<text x="500" y="{126 + i * 44}" font-size="36" font-weight="700" letter-spacing="-.8" fill="{{{{c:on_night}}}}" {F_DISPLAY}>{esc(t)}</text>'
                 for i, t in enumerate(head_lines))
    sy = 126 + len(head_lines) * 44 - 6

    pills, widths = [], []
    for i, l in enumerate(links[:4]):
        p, w = pill(0, 0, l, 13, "night2", "glow", "on_night", "glow" if i == 0 else None, 18, 34)
        pills.append(p)
        widths.append(w)
    total = sum(widths) + 12 * (len(widths) - 1)
    px, row = 500 - total / 2, []
    for p, w in zip(pills, widths):
        row.append(f'<g transform="translate({px:.0f} 0)">{p}</g>')
        px += w + 12

    defs = ('<linearGradient id="nightbg" x2="1" y2="1"><stop stop-color="{{c:night}}"/>'
            '<stop offset="1" stop-color="{{c:night2}}"/></linearGradient>'
            '<linearGradient id="ribbon" x2="1"><stop stop-color="{{c:deep}}"/>'
            '<stop offset="1" stop-color="{{c:night2}}"/></linearGradient>'
            f'<clipPath id="fclip"><rect width="{W}" height="{H}" rx="20"/></clipPath>')
    label = f"{kicker}. {headline} {sub} " + " · ".join(links)
    return f"""{svg_open(W, H, label, "", defs)}
  <g clip-path="url(#fclip)">
    <rect width="{W}" height="{H}" fill="url(#nightbg)"/>
    <g class="drift">
      <path d="M-70 170 C50 110 90 220 210 220 S340 310 440 350 V400 H-70Z" fill="url(#ribbon)" opacity=".9"/>
      <path d="M-70 188 C50 128 90 238 210 238 S340 318 420 340" fill="none" stroke="{{{{c:glow}}}}" stroke-opacity=".6"/>
    </g>
    <g class="drift2">
      <path d="M860 -60 C780 6 910 30 880 100 S930 226 1040 250 V-60Z" fill="url(#ribbon)" opacity=".9"/>
      <path d="M884 -60 C804 6 934 30 904 100 S954 226 1064 250" fill="none" stroke="{{{{c:glow}}}}" stroke-opacity=".5"/>
    </g>
    <g fill="none" stroke="{{{{c:glow}}}}" stroke-opacity=".6">
      <circle class="float" cx="70" cy="60" r="9"/><circle class="float" style="animation-delay:-2s" cx="950" cy="160" r="7"/>
    </g>
    {sparkle(160, 90, 7, "glow", "twinkle", .3)}
    {sparkle(840, 250, 9, "glow", "twinkle", 1.4)}
    {sparkle(800, 60, 4, "on_night", "twinkle", 2.2)}
    <g text-anchor="middle" {F_BODY}>
      <text class="rise d1" x="500" y="74" font-size="12" font-weight="600" letter-spacing="3.4" fill="{{{{c:glow}}}}">{esc(kicker.upper())}</text>
      <g class="rise d2">{hs}</g>
      {f'<text class="rise d3" x="500" y="{sy + 22}" font-size="15" fill="{{{{c:on_night2}}}}">{esc(sub)}</text>' if sub else ""}
    </g>
    <g class="rise d4" text-anchor="start" {F_BODY}><g transform="translate(0 {sy + 46})">{"".join(row)}</g></g>
  </g>
</svg>"""


GENERATORS = {
    "hero": hero, "divider": divider, "about": about,
    "stack": stack, "pillars": pillars, "footer": footer,
}
