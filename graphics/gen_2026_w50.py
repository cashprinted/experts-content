"""Week 50 (2026) static graphics for The Experts Agency: 4 concepts x (4:5 feed, 9:16 stories/reels).
Copied from gen_2026_w49.py; same helpers, page shell and Stories layout. Writes .dc.html artboards plus
boards.json (the page to add to the Design canvas; merge it into the live canvas.json, never overwrite)."""
import json, os, sys

# Output folder for the canvas files (project/canvas.json + project/*.dc.html)
ROOT = sys.argv[1] if len(sys.argv) > 1 else "renders/canvas-w50"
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


ICONS.update({
    # Lucide (ISC) line icons, 24 px grid
    "car": '<path d="M19 17h2c.6 0 1-.4 1-1v-3c0-.9-.7-1.7-1.5-1.9C18.7 10.6 16 10 16 10s-1.3-1.4-2.2-2.3c-.5-.4-1.1-.7-1.8-.7H5c-.6 0-1.1.4-1.4.9l-1.4 2.9A3.7 3.7 0 0 0 2 12v4c0 .6.4 1 1 1h2"></path><circle cx="7" cy="17" r="2"></circle><path d="M9 17h6"></path><circle cx="17" cy="17" r="2"></circle>',
})
ARROW = '<path d="M5 12h14"></path><path d="m12 5 7 7-7 7"></path>'


def cal_page(left, top, w, h, month, year, day, rot, live):
    """Tear-off calendar page. live = brass header on paper; otherwise a dim onyx page."""
    head_bg, head_fg = (BRASS, ONYX) if live else ("#2A2720", "rgba(247,245,240,0.55)")
    body_bg, body_fg = (PAPER, ONYX) if live else ("#1B1915", "rgba(247,245,240,0.38)")
    rings = "".join(f'<div style="width: 18px; height: 18px; border-radius: 9px; background: {ONYX}; box-shadow: inset 0 0 0 3px {"#6B5A2A" if live else "#3A362C"}"></div>' for _ in range(2))
    hh = round(h * 0.25)
    return (f'<div style="{A} left: {left}px; top: {top}px; width: {w}px; height: {h}px; transform: rotate({rot}deg); '
            f'box-shadow: 0 30px 70px rgba(0,0,0,0.6); display: flex; flex-direction: column; overflow: hidden; border-radius: 6px">'
            f'<div style="height: {hh}px; flex: none; background: {head_bg}; color: {head_fg}; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 6px; position: relative">'
            f'<div style="{A} top: 12px; left: 0; right: 0; display: flex; justify-content: space-between; padding: 0 {w * 0.2:.0f}px">{rings}</div>'
            f'<div style="font-size: {w * 0.105:.0f}px; line-height: 1; font-weight: 750; letter-spacing: 0.08em; margin-top: 18px; {CAPS}">{month}</div>'
            f'<div style="font-size: {w * 0.06:.0f}px; line-height: 1; font-weight: 600; letter-spacing: 0.2em">{year}</div></div>'
            f'<div style="flex: 1; background: {body_bg}; color: {body_fg}; display: flex; align-items: center; justify-content: center; '
            f'font-size: {w * 0.55:.0f}px; line-height: 1; font-weight: 700; font-stretch: 112%">{day}</div></div>')


def new_year():
    return "\n".join([
        logo(44, 280),
        eyebrow(168, "Auto insurance"),
        headline(214, [("Don&#39;t take", BONE), ("this year&#39;s rate", BONE), ("into 2027.", BRASS)], 70, 82),
        body(484, "Send us your auto policy before the new year. We&#39;ll shop it and show you what you could be saving.", 28, 36, 450, SOFT, 840),
        cal_page(190, 690, 300, 350, "Dec", "2026", "31", -8, False),
        f'<div style="{A} left: 494px; top: 840px">{icon(ARROW, 64, BRASS, 2)}</div>',
        cal_page(570, 630, 330, 400, "Jan", "2027", "1", 4, True),
        body(1110, "Every month you wait is another month at your old rate.", 28, 36, 650, BONE, 960),
    ])


def limits():
    rows = [skel("Vehicles", [64]), skel("Liability limits", [40, 40], True), skel("Collision", [56]), skel("Comprehensive", [48]), skel("Uninsured motorist", [52])]
    lens = (f'<svg aria-hidden="true" viewBox="0 0 300 300" width="300" height="300" style="{A} left: 500px; top: 690px; display: block" fill="none" stroke="{BRASS}" stroke-linecap="round">'
            f'<circle cx="120" cy="120" r="92" stroke-width="14" fill="rgba(194,162,76,0.10)"></circle>'
            f'<circle cx="120" cy="120" r="72" stroke-width="2" stroke-opacity="0.6"></circle>'
            f'<path d="M188 188 L272 272" stroke-width="30"></path></svg>')
    return "\n".join([
        logo(44, 280),
        eyebrow(168, "Auto insurance"),
        headline(214, [("What&#39;s the most", BONE), ("your auto policy", BONE), ("will pay?", BRASS)], 68, 80),
        body(474, "It&#39;s called your liability limit, and it&#39;s on your declarations page. Send it to us and we&#39;ll review it free.", 28, 36, 450, SOFT, 880),
        paper(270, 600, 440, 452, "Auto declarations", rows, -3),
        lens,
        body(1126, "Know your limits before you need them.", 30, 38, 650, BONE, 960),
    ])


SEMI = ('<rect x="3" y="6" width="66" height="28" rx="3"></rect>'                       # trailer
        '<path d="M69 30 H74"></path>'                                                       # coupling
        '<path d="M74 34 V12 a2 2 0 0 1 2 -2 H90 L100 22 H108 a3 3 0 0 1 3 3 V34 Z"></path>'  # tractor cab
        '<path d="M89 13 V22 H97"></path>'                                                   # window
        '<path d="M3 34 H111"></path>'                                                       # chassis
        '<circle cx="15" cy="38" r="5" fill="#0F0F0F"></circle><circle cx="28" cy="38" r="5" fill="#0F0F0F"></circle>'
        '<circle cx="84" cy="38" r="5" fill="#0F0F0F"></circle><circle cx="101" cy="38" r="5" fill="#0F0F0F"></circle>')


def fleet():
    def truck(x, y, dashed=False):
        style = 'stroke-dasharray="4 3.2"' if dashed else ""
        op = 0.8 if dashed else 1
        return (f'<svg aria-hidden="true" viewBox="0 0 114 46" width="380" height="153" style="{A} left: {x}px; top: {y}px; display: block; opacity: {op}" fill="none" '
                f'stroke="{BRASS}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" {style}>{SEMI}</svg>')
    plus = (f'<div style="{A} left: 908px; top: 808px; width: 92px; height: 92px; border-radius: 46px; background: {BRASS}; display: flex; align-items: center; justify-content: center; box-shadow: 0 0 0 12px rgba(194,162,76,0.14)">'
            + icon('<path d="M5 12h14"></path><path d="M12 5v14"></path>', 54, ONYX, 2.6) + '</div>')
    return "\n".join([
        logo(44, 280),
        eyebrow(168, "Trucking companies"),
        headline(214, [("Adding a truck", BONE), ("in 2027?", BONE)], 80, 90),
        f'<div style="{A} left: 40px; right: 40px; top: 410px; font-size: 44px; line-height: 52px; font-weight: 650; letter-spacing: 0.02em; color: {BRASS}; {CAPS}">Shop your policy first</div>',
        body(486, "New trucks and new drivers mean policy changes. Let us shop your coverage before the next one rolls.", 28, 36, 450, SOFT, 860),
        truck(112, 640), truck(572, 640),
        truck(112, 860), truck(572, 860, True),
        plus,
        body(1110, "Commercial trucking insurance in 14 states.", 30, 38, 650, BONE, 960),
    ])


def quote_card(left, top, rot, front=False):
    rows = ([skel("Coverages", [82, 66]), skel("Deductibles", [54]), skel("Premium", [36])] if front else
            ["".join(f'<div style="height: 12px; width: {w}%; border-radius: 6px; background: {RULE}"></div>' for w in ws) for ws in ([70, 56], [48], [62, 40], [34])])
    return (f'<div style="{A} left: {left}px; top: {top}px; width: 340px; height: 430px; box-sizing: border-box; padding: 36px 38px 0; '
            f'background: {PAPER if front else "#E4E0D6"}; transform: rotate({rot}deg); box-shadow: 0 30px 70px rgba(0,0,0,{0.6 if front else 0.5}); '
            f'display: flex; flex-direction: column; gap: 22px; text-align: left; overflow: hidden">'
            f'<div style="font-size: 20px; line-height: 24px; font-weight: 700; letter-spacing: 0.12em; color: {ONYX}; {CAPS}">{"Quote" if front else ""}</div>'
            f'<div style="height: 2px; background: {ONYX}; flex: none"></div>{"".join(rows)}</div>')


def compare():
    return "\n".join([
        logo(44, 280),
        eyebrow(168, "Independent agency"),
        headline(214, [("One quote isn&#39;t", BONE), ("a comparison.", BRASS)], 70, 84),
        body(412, "We&#39;re independent. We shop your coverage and show you the options side by side.", 28, 36, 450, SOFT, 800),
        quote_card(186, 590, -10), quote_card(554, 590, 10), quote_card(370, 556, 0, True),
        stamp(600, 800, "Side by", "side", -14),
        body(1112, "Auto, home, business and trucking.", 30, 38, 650, BONE, 960),
    ])


CONCEPTS = [
    ("NewYearRate", "New year rate", new_year, FINE),
    ("LiabilityLimits", "Auto liability limits", limits, FINE_EXPLAIN),
    ("FleetGrowth", "Trucking fleet growth", fleet, FINE),
    ("OneQuote", "One quote", compare, FINE),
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
        name = f"W50-{key}-{kind}.dc.html"
        open(f"{ROOT}/project/{name}", "w").write(page(f"{title} {kind.replace('x', ':')}", build(fn, fine_text), w, h))
        boards[name] = {"x": x, "y": y, "w": w, "h": h, "title": f"W50 {title} {kind.replace('x', ':')}"}
        order.append(name); files.append(name)
json.dump({"boards": boards, "order": order,
           "notes": {"week50": {"x": 0, "y": -320, "text": "Week 50 graphics: 4:5 feed and 9:16 Stories/Reels", "kind": "title1", "maxW": 2240}}},
          open(f"{ROOT}/project/boards.json", "w"), indent=1)
print("\n".join(files))
