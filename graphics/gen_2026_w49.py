"""Week 49 (2026) static graphics for The Experts Agency: 4 concepts x (4:5 feed, 9:16 stories/reels).
Copied from gen_2026_w48.py; same helpers, page shell and Stories layout. Writes .dc.html artboards plus
boards.json (the page to add to the Design canvas; merge it into the live canvas.json, never overwrite)."""
import json, os, sys

# Output folder for the canvas files (project/canvas.json + project/*.dc.html)
ROOT = sys.argv[1] if len(sys.argv) > 1 else "renders/canvas-w49"
os.makedirs(f"{ROOT}/project", exist_ok=True)

ONYX, BRASS, BRASS_DEEP, BONE = "#0F0F0F", "#C2A24C", "#8A6F2B", "#F7F5F0"
LOGO = "/_blob/d91c389046288165979f5493ce1850a3"
TRUCK = "/_blob/774f3a7e5b26639268ac9df34cc5f07a"
FINE = "Coverage and pricing subject to underwriting and state availability."


def icon(paths, size=46, color=BRASS, sw=1.6):
    return (f'<svg aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{paths}</svg>')


ICONS = {
    "bandage": '<path d="M10 10.01h.01"></path><path d="M10 14.01h.01"></path><path d="M14 10.01h.01"></path><path d="M14 14.01h.01"></path><path d="M18 6v12"></path><path d="M6 6v12"></path><rect x="2" y="6" width="20" height="12" rx="2"></rect>',
    "house": '<path d="M15 21v-8a1 1 0 0 0-1-1h-4a1 1 0 0 0-1 1v8"></path><path d="M3 10a2 2 0 0 1 .709-1.528l7-6a2 2 0 0 1 2.582 0l7 6A2 2 0 0 1 21 10v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path>',
    "megaphone": '<path d="M11 6a13 13 0 0 0 8.4-2.8A1 1 0 0 1 21 4v12a1 1 0 0 1-1.6.8A13 13 0 0 0 11 14H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2z"></path><path d="M6 14a12 12 0 0 0 2.4 7.2 2 2 0 0 0 3.2-2.4A8 8 0 0 1 10 14"></path><path d="M8 6v8"></path>',
    "scale": '<path d="M12 3v18"></path><path d="m19 8 3 8a5 5 0 0 1-6 0zV7"></path><path d="M3 7h1a17 17 0 0 0 8-2 17 17 0 0 0 8 2h1"></path><path d="m5 8 3 8a5 5 0 0 1-6 0zV7"></path><path d="M7 21h10"></path>',
}

A = "position: absolute;"
CAPS = "font-stretch: 125%; text-transform: uppercase; white-space: nowrap;"


def logo(top, w):
    return f'<img src="{LOGO}" alt="The Experts Agency" style="{A} left: {540 - w / 2:.0f}px; top: {top}px; width: {w}px; display: block">'


def eyebrow(top, text, size=26):
    return f'<div style="{A} left: 40px; right: 40px; top: {top}px; font-size: {size}px; line-height: {size + 8}px; font-weight: 600; letter-spacing: 0.16em; color: {BRASS}; {CAPS}">{text}</div>'


def headline(top, lines, size, lh):
    spans = "".join(f'<span style="display: block; color: {c}">{t}</span>' for t, c in lines)
    return f'<h1 style="{A} left: 30px; right: 30px; top: {top}px; margin: 0; font-size: {size}px; line-height: {lh}px; font-weight: 580; letter-spacing: 0.01em; {CAPS}">{spans}</h1>'


def body(top, text, size=28, lh=36, weight=450, color=BONE, width=860):
    return f'<p style="{A} left: {540 - width / 2:.0f}px; width: {width}px; top: {top}px; margin: 0; font-size: {size}px; line-height: {lh}px; font-weight: {weight}; color: {color}">{text}</p>'


def fine(top, text=FINE):
    return f'<div style="{A} left: 40px; right: 40px; top: {top}px; font-size: 16px; line-height: 20px; font-weight: 500; color: rgba(247,245,240,0.66)">{text}</div>'


BAR = (f'<div style="{A} left: 0; right: 0; bottom: 0; height: 96px; display: flex; align-items: center; justify-content: center; gap: 26px; '
       f'background: {BRASS}; color: {ONYX}; font-size: 34px; font-weight: 700; white-space: nowrap">'
       f'<span style="font-stretch: 112%; letter-spacing: 0.02em">GET A FREE QUOTE</span>'
       f'<span style="width: 2px; height: 32px; background: {ONYX}"></span><span>(929) 675-2948</span></div>')


# ---------- concept content (1080 x 1350 coordinate space; bar occupies 1254-1350) ----------
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAP = json.load(open(os.path.join(ROOT_DIR, "brand/us-map-licensed.json")))
FINE_EXPLAIN = "Coverage varies by policy and is subject to underwriting."
PAPER, RULE, LABEL = "#F2EFE8", "#DAD5C9", "#6B665C"

ICONS.update({
    "umbrella": '<path d="M22 12a10.06 10.06 1 0 0-20 0Z"></path><path d="M12 12v8a2 2 0 0 0 4 0"></path><path d="M12 2v1"></path>',
    "lock": '<rect width="18" height="11" x="3" y="11" rx="2" ry="2"></rect><path d="M7 11V7a5 5 0 0 1 10 0v4"></path>',
    "truck": '<path d="M14 18V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v11a1 1 0 0 0 1 1h2"></path><path d="M15 18H9"></path><path d="M19 18h2a1 1 0 0 0 1-1v-3.65a1 1 0 0 0-.22-.624l-3.48-4.35A1 1 0 0 0 17.52 8H14"></path><circle cx="17" cy="18" r="2"></circle><circle cx="7" cy="18" r="2"></circle>',
})


def skel(label, widths, hi=False):
    bars = "".join(f'<div style="height: 12px; width: {w}%; border-radius: 6px; background: {RULE}"></div>' for w in widths)
    lab = f'<div style="font-size: 14px; line-height: 16px; font-weight: 650; letter-spacing: 0.12em; color: {BRASS_DEEP if hi else LABEL}; {CAPS}">{label}</div>'
    box = f"border: 3px solid {BRASS_DEEP}; border-radius: 8px; padding: 12px 14px; margin: -15px -17px;" if hi else ""
    return f'<div style="display: flex; flex-direction: column; gap: 10px; {box}">{lab}{bars}</div>'


def paper(left, top, w, h, title, rows, rot=-3):
    back = f'<div style="{A} left: {left + 14}px; top: {top + 16}px; width: {w}px; height: {h}px; background: #24221D; transform: rotate({rot + 8}deg)"></div>'
    card = (f'<div style="{A} left: {left}px; top: {top}px; width: {w}px; height: {h}px; box-sizing: border-box; padding: 40px 44px 0; overflow: hidden; '
            f'background: {PAPER}; transform: rotate({rot}deg); box-shadow: 0 30px 70px rgba(0,0,0,0.6); display: flex; flex-direction: column; gap: 24px; text-align: left">'
            f'<div style="font-size: 21px; line-height: 24px; font-weight: 700; letter-spacing: 0.12em; color: {ONYX}; {CAPS}">{title}</div>'
            f'<div style="height: 2px; background: {ONYX}; flex: none"></div>{"".join(rows)}</div>')
    return back + card


def stamp(left, top, small, big, rot=-14):
    return (f'<div style="{A} left: {left}px; top: {top}px; width: 210px; height: 210px; box-sizing: border-box; border-radius: 50%; border: 6px solid {BRASS_DEEP}; '
            f'transform: rotate({rot}deg); display: flex; align-items: center; justify-content: center">'
            f'<div style="width: 176px; height: 176px; box-sizing: border-box; border-radius: 50%; border: 2px solid {BRASS_DEEP}; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 2px; color: {BRASS_DEEP}; font-weight: 750; {CAPS}">'
            f'<span style="font-size: 20px; line-height: 24px; letter-spacing: 0.12em; font-stretch: 100%">{small}</span><span style="font-size: 25px; line-height: 28px; letter-spacing: 0.02em; font-stretch: 100%">{big}</span></div></div>')


ICONS.update({
    # Lucide (ISC) and Tabler (MIT) line icons, 24 px grid
    "snowflake": '<path d="M2 12h20"></path><path d="M12 2v20"></path><path d="m20 16-4-4 4-4"></path><path d="m4 8 4 4-4 4"></path><path d="m16 4-4 4-4-4"></path><path d="m8 20 4-4 4 4"></path>',
    "briefcase": '<path d="M16 20V4a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"></path><rect width="20" height="14" x="2" y="6" rx="2"></rect>',
    "hardhat": '<path d="M10 10V5a1 1 0 0 1 1-1h2a1 1 0 0 1 1 1v5"></path><path d="M14 6a6 6 0 0 1 6 6v3"></path><path d="M4 15v-3a6 6 0 0 1 6-6"></path><rect x="2" y="15" width="20" height="4" rx="1"></rect>',
    "store": '<path d="M3 21h18"></path><path d="M5 21V10"></path><path d="M19 21V10"></path><path d="M3 10l2-6h14l2 6"></path><path d="M3 10a3 3 0 0 0 6 0a3 3 0 0 0 6 0a3 3 0 0 0 6 0"></path><path d="M10 21v-5h4v5"></path>',
    "motorbike": '<circle cx="5" cy="16" r="3"></circle><circle cx="19" cy="16" r="3"></circle><path d="M7.5 14h5l4 -4h-10.5m1.5 4l4 -4"></path><path d="M13 6h2l1.5 3l2 4"></path>',
    "camera": '<path d="M14.5 4h-5L7 7H4a2 2 0 0 0-2 2v9a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V9a2 2 0 0 0-2-2h-3l-2.5-3z"></path><circle cx="12" cy="13" r="3"></circle>',
})
SOFT = "rgba(247,245,240,0.82)"


def one_photo():
    rows = [skel("Named insured", [72]), skel("Policy period", [54]), skel("Coverages", [86, 70, 58]), skel("Total premium", [38])]
    c, L, T, W, H = BRASS, 292, 588, 496, 560   # viewfinder corners around the page
    k = 64
    corners = (f'<svg aria-hidden="true" viewBox="0 0 {W} {H}" width="{W}" height="{H}" style="{A} left: {L}px; top: {T}px; display: block" fill="none" stroke="{c}" stroke-width="7" stroke-linecap="round">'
               f'<path d="M4 {k}V4h{k}"></path><path d="M{W - k - 4} 4h{k}v{k}"></path><path d="M{W - 4} {H - k - 4}v{k}h-{k}"></path><path d="M{k + 4} {H - 4}H4v-{k}"></path></svg>')
    return "\n".join([
        logo(44, 280),
        eyebrow(168, "Already insured?"),
        headline(214, [("No time to shop", BONE), ("your insurance?", BONE), ("Send one photo.", BRASS)], 64, 76),
        body(462, "Snap your declarations page. We&#39;ll shop it and show you what you could be saving.", 28, 36, 450, SOFT, 820),
        paper(340, 630, 400, 476, "Declarations", rows, -3),
        corners,
        f'<div style="{A} left: 742px; top: 1058px; width: 108px; height: 108px; border-radius: 54px; background: {BRASS}; display: flex; align-items: center; justify-content: center; box-shadow: 0 18px 40px rgba(0,0,0,0.55)">{icon(ICONS["camera"], 56, ONYX, 1.8)}</div>',
    ])


def frozen_pipe():
    pipe = "M-20 170 H520 A90 90 0 0 1 610 260 V392"
    drops = "".join(
        f'<path transform="translate({x} {y}) scale({s})" d="M12 22a7 7 0 0 0 7-7c0-2-1-3.9-3-5.5s-3.5-4-4-6.5c-.5 2.5-2 4.9-4 6.5C6 11.1 5 13 5 15a7 7 0 0 0 7 7z" fill="{BRASS}" stroke="none"></path>'
        for x, y, s in [(318, 232, 1.5), (344, 296, 1.2), (310, 356, 1.0)])
    flakes = "".join(f'<g transform="translate({x} {y}) scale({s})" stroke="{BONE}" stroke-opacity="0.75" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" fill="none">{ICONS["snowflake"]}</g>'
                     for x, y, s in [(120, 40, 2.6), (420, 20, 2.0), (720, 70, 3.2), (820, 300, 2.2), (60, 300, 1.8)])
    flange = lambda x: f'<rect x="{x}" y="112" width="30" height="116" rx="5" fill="#1A1813" stroke="{BRASS}" stroke-width="6"></rect>'
    svg = (f'<svg aria-label="A frozen pipe with a crack, dripping water" viewBox="0 0 1000 470" width="1000" height="470" style="{A} left: 40px; top: 560px; display: block">'
           f'{flakes}'
           f'<path d="{pipe}" fill="none" stroke="{BRASS}" stroke-width="96"></path>'
           f'<path d="{pipe}" fill="none" stroke="#1A1813" stroke-width="84"></path>'
           f'{flange(160)}{flange(500)}<rect x="552" y="384" width="116" height="30" rx="5" fill="#1A1813" stroke="{BRASS}" stroke-width="6"></rect><rect x="580" y="414" width="60" height="34" fill="#1A1813" stroke="{BRASS}" stroke-width="6"></rect>'
           f'<path d="M322 128 L336 150 L318 168 L340 190 L328 212" fill="none" stroke="{BONE}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"></path>'
           f'<path d="M150 132 H470" stroke="{BONE}" stroke-opacity="0.55" stroke-width="5" stroke-linecap="round" stroke-dasharray="2 16"></path>'
           f'{drops}</svg>')
    return "\n".join([
        logo(44, 280),
        eyebrow(168, "Homeowners"),
        headline(214, [("Does your home", BONE), ("policy cover a", BONE), ("frozen pipe?", BRASS)], 64, 76),
        body(462, "It depends on the policy. Send us your declarations page and we&#39;ll review it free.", 28, 36, 450, SOFT, 760),
        svg,
        body(1086, "Find out before the first freeze.", 30, 38, 650, BONE, 960),
    ])


def business():
    import math
    cx, cy, r = 540, 830, 236
    items = [("scale", "General liability"), ("truck", "Commercial auto"), ("hardhat", "Workers comp"), ("umbrella", "Umbrella"), ("store", "Business property")]
    out, lines = [], []
    for n, (ic, label) in enumerate(items):
        a = math.radians(-90 + n * 72)
        x, y = cx + 1.23 * r * math.cos(a), cy + r * math.sin(a)
        ux, uy = math.cos(a), math.sin(a)
        lines.append(f'<line x1="{cx + 104 * ux:.0f}" y1="{cy + 104 * uy:.0f}" x2="{x - 50 * ux:.0f}" y2="{y - 50 * uy:.0f}"></line>')
        circ = (f'<div style="width: 92px; height: 92px; box-sizing: border-box; border-radius: 46px; border: 2px solid {BRASS}; background: {ONYX}; display: flex; align-items: center; justify-content: center">{icon(ICONS[ic], 50, BRASS, 1.6)}</div>')
        lab = f'<div style="font-size: 21px; line-height: 24px; font-weight: 650; letter-spacing: 0.08em; color: {BONE}; {CAPS}; font-stretch: 100%">{label}</div>'
        top_item = n == 0
        out.append(f'<div style="{A} left: {x - 140:.0f}px; top: {y - (78 if top_item else 46):.0f}px; width: 280px; display: flex; flex-direction: column; align-items: center; gap: 8px">'
                   + (lab + circ if top_item else circ + lab) + '</div>')
    web = (f'<svg aria-hidden="true" viewBox="0 0 1080 1350" width="1080" height="1350" style="{A} left: 0; top: 0; display: block" stroke="{BRASS}" stroke-opacity="0.5" stroke-width="2" stroke-dasharray="6 10">'
           f'{"".join(lines)}</svg>')
    hub = (f'<div style="{A} left: {cx - 92}px; top: {cy - 92}px; width: 184px; height: 184px; border-radius: 92px; background: {BRASS}; display: flex; align-items: center; justify-content: center; box-shadow: 0 0 0 14px rgba(194,162,76,0.14)">'
           f'{icon(ICONS["briefcase"], 96, ONYX, 1.6)}</div>')
    return "\n".join([
        logo(44, 280),
        eyebrow(168, "Business insurance"),
        headline(214, [("Running a business", BONE), ("on one policy?", BRASS)], 64, 76),
        body(386, "Vehicles, employees and bigger claims can each need their own policy.", 28, 36, 450, SOFT, 960),
        web, hub, *out,
        body(1138, "We&#39;ll review what you carry and quote what fits.", 29, 36, 600, BONE, 960),
    ])


BIKE = (f'<svg aria-label="Motorcycle line drawing" viewBox="0 0 240 140" width="720" height="420" style="{A} left: 180px; top: 590px; display: block" '
        f'fill="none" stroke="{BRASS}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round">'
        '<circle cx="48" cy="100" r="32"></circle><circle cx="192" cy="100" r="32"></circle>'
        f'<circle cx="48" cy="100" r="5" fill="{BRASS}"></circle><circle cx="192" cy="100" r="5" fill="{BRASS}"></circle>'
        '<path d="M8 84 A42 42 0 0 1 62 56"></path>'            # rear fender
        '<path d="M60 54 H112"></path>'                          # seat
        '<path d="M108 54 Q138 32 168 44 L162 60 H108 Z"></path>'  # tank
        '<rect x="94" y="70" width="52" height="34" rx="6"></rect><path d="M104 78 H136 M104 87 H136 M104 96 H136" stroke-width="3"></path>'  # engine
        '<path d="M66 58 L94 82"></path><path d="M146 74 L166 54"></path>'  # frame
        '<path d="M48 100 L94 96"></path>'                       # swingarm
        '<path d="M90 114 L150 118"></path>'                     # exhaust
        '<path d="M192 100 L164 26"></path><path d="M150 22 L176 26"></path>'  # fork, bars
        '<circle cx="176" cy="48" r="8"></circle>'               # headlight
        '<path d="M160 80 A40 40 0 0 1 226 82"></path>'           # front fender
        '</svg>')


def motorcycle():
    flakes = "".join(f'<div style="{A} left: {x}px; top: {y}px; opacity: {o}">{icon(ICONS["snowflake"], s, BONE, 1.3)}</div>'
                     for x, y, s, o in [(150, 600, 54, 0.7), (860, 580, 64, 0.75), (70, 860, 40, 0.5), (960, 900, 44, 0.55), (950, 720, 34, 0.45)])
    return "\n".join([
        logo(44, 280),
        eyebrow(168, "Motorcycle insurance"),
        headline(214, [("Bike parked", BONE), ("for winter?", BONE)], 80, 90),
        f'<div style="{A} left: 40px; right: 40px; top: 410px; font-size: 44px; line-height: 52px; font-weight: 650; letter-spacing: 0.02em; color: {BRASS}; {CAPS}">Shop your policy now</div>',
        body(482, "Compare before riding season. Send us your current policy and we&#39;ll show you what you could be saving.", 28, 36, 450, SOFT, 840),
        flakes,
        BIKE,
        f'<div style="{A} left: 160px; width: 760px; top: 1000px; height: 3px; border-radius: 2px; background: rgba(194,162,76,0.55)"></div>',
        body(1062, "Motorcycle insurance in 14 states.", 30, 38, 650, BONE, 960),
    ])


CONCEPTS = [
    ("OnePhoto", "One photo", one_photo, FINE),
    ("FrozenPipe", "Frozen pipe", frozen_pipe, FINE_EXPLAIN),
    ("BusinessPolicies", "Business policies", business, FINE),
    ("Motorcycle", "Motorcycle off-season", motorcycle, FINE),
]

def page(title, inner, w, h):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,100..900&amp;display=swap" rel="stylesheet">
<style>
body{{margin:0}}
a{{color:{BRASS}}}a:hover{{color:{BONE}}}
</style>
</helmet>
<div style="position: relative; width: {w}px; height: {h}px; overflow: hidden; background: {ONYX}; color: {BONE}; font-family: 'Archivo', Helvetica, Arial, sans-serif; -webkit-font-smoothing: antialiased; text-align: center">
{inner}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
  renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''


def feed(fn, fine_text):
    return fn() + "\n" + fine(1208, fine_text) + "\n" + BAR


def story(fn, fine_text):
    # Stories/Reels: 4:5 content (without bar) scaled 0.8 inside the safe area; Reels UI covers the bottom 35%.
    inner = (f'<div style="{A} left: 0; top: 236px; width: 1080px; height: 1220px">{fn()}</div>'
             f'<div style="{A} left: 0; right: 0; top: 1492px; display: flex; align-items: center; justify-content: center; gap: 22px; font-size: 34px; line-height: 40px; font-weight: 700; color: {BRASS}; white-space: nowrap">'
             f'<span style="font-stretch: 112%; letter-spacing: 0.02em">GET A FREE QUOTE</span><span style="width: 2px; height: 30px; background: {BRASS}"></span><span>(929) 675-2948</span></div>'
             f'<div style="{A} left: 40px; right: 40px; top: 1552px; font-size: 16px; line-height: 20px; font-weight: 500; color: rgba(247,245,240,0.66)">{fine_text}</div>')
    return inner



# Page for the Design canvas: boards placed in a 2-column grid; names carry the week so they never clash.
boards, order, files = {}, [], []
for i, (key, title, fn, fine_text) in enumerate(CONCEPTS):
    y = i * 2160
    for kind, w, h, x, build in [("4x5", 1080, 1350, 0, feed), ("9x16", 1080, 1920, 1160, story)]:
        name = f"W49-{key}-{kind}.dc.html"
        open(f"{ROOT}/project/{name}", "w").write(page(f"{title} {kind.replace('x', ':')}", build(fn, fine_text), w, h))
        boards[name] = {"x": x, "y": y, "w": w, "h": h, "title": f"W49 {title} {kind.replace('x', ':')}"}
        order.append(name); files.append(name)
json.dump({"boards": boards, "order": order,
           "notes": {"week49": {"x": 0, "y": -320, "text": "Week 49 graphics: 4:5 feed and 9:16 Stories/Reels", "kind": "title1", "maxW": 2240}}},
          open(f"{ROOT}/project/boards.json", "w"), indent=1)
print("\n".join(files))
