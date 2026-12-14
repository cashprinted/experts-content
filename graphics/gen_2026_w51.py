"""Week 51 (2026) static graphics for The Experts Agency: 4 concepts x (4:5 feed, 9:16 stories/reels).
Copied from gen_2026_w50.py; same helpers, page shell and Stories layout. Writes .dc.html artboards plus
boards.json (the page to add to the Design canvas; merge it into the live canvas.json, never overwrite)."""
import json, os, sys

# Output folder for the canvas files (project/canvas.json + project/*.dc.html)
ROOT = sys.argv[1] if len(sys.argv) > 1 else "renders/canvas-w51"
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


ICONS.update({
    # Lucide (ISC) line icons, 24 px grid
    "mappin": '<path d="M20 10c0 4.993-5.539 10.193-7.399 11.799a1 1 0 0 1-1.202 0C9.539 20.193 4 14.993 4 10a8 8 0 0 1 16 0"></path><circle cx="12" cy="10" r="3"></circle>',
    "circle": '<circle cx="12" cy="12" r="5"></circle>',
})


def home_auto():
    home = paper(150, 548, 400, 470, "Home policy", [skel("Dwelling", [70]), skel("Personal property", [56]), skel("Liability", [80, 62])], rot=-6)
    auto = paper(530, 566, 400, 470, "Auto policy", [skel("Vehicles", [64]), skel("Drivers", [50]), skel("Liability", [76, 58])], rot=5)
    return "\n".join([
        logo(44, 280),
        headline(170, [("Home and auto?", BONE), ("Shop both at once.", BRASS)], 62, 76),
        body(366, "Send us both declarations pages.", 32, 40, 620),
        body(412, "We&#39;ll shop them together and show you the numbers side by side.", 26, 34, 450, SOFT, 960),
        home, auto,
        f'<div style="{A} left: 128px; top: 488px">{icon(ICONS["house"], 64, BRASS, 1.6)}</div>',
        f'<div style="{A} left: 880px; top: 500px">{icon(ICONS["car"], 64, BRASS, 1.6)}</div>',
        stamp(720, 860, "Shopped", "Together", -12),
        body(1112, "Two policies. Two renewals. One call.", 30, 38, 620, BONE, 960),
    ])


def moving():
    box = (f'<svg aria-hidden="true" viewBox="0 0 560 420" width="560" height="420" style="{A} left: 260px; top: 500px; display: block; overflow: visible">'
           # paper policy rising out of the box
           f'<g transform="rotate(-7 280 150)"><rect x="170" y="20" width="220" height="250" rx="4" fill="{PAPER}"></rect>'
           f'<rect x="196" y="48" width="130" height="12" rx="6" fill="{ONYX}"></rect><rect x="196" y="72" width="168" height="3" fill="{ONYX}"></rect>'
           f'<rect x="196" y="96" width="140" height="11" rx="5.5" fill="{RULE}"></rect><rect x="196" y="122" width="104" height="11" rx="5.5" fill="{RULE}"></rect>'
           f'<rect x="196" y="148" width="150" height="11" rx="5.5" fill="{RULE}"></rect></g>'
           # back flaps
           f'<path d="M90 170 L40 110 L260 110 L280 170 Z" fill="#1A1915" stroke="{BRASS}" stroke-width="5" stroke-linejoin="round"></path>'
           f'<path d="M470 170 L520 110 L300 110 L280 170 Z" fill="#1A1915" stroke="{BRASS}" stroke-width="5" stroke-linejoin="round"></path>'
           # front face
           f'<rect x="90" y="170" width="380" height="230" fill="#1A1915" stroke="{BRASS}" stroke-width="5" stroke-linejoin="round"></rect>'
           f'<path d="M90 170 L60 230 L90 230" fill="none" stroke="{BRASS}" stroke-width="5" stroke-linejoin="round"></path>'
           f'<path d="M470 170 L500 230 L470 230" fill="none" stroke="{BRASS}" stroke-width="5" stroke-linejoin="round"></path>'
           f'<rect x="240" y="170" width="80" height="60" fill="none" stroke="rgba(194,162,76,0.5)" stroke-width="4"></rect>'
           f'<g transform="translate(170 268) scale(2.6)" fill="none" stroke="{BRASS}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">{ICONS["house"]}</g>'
           f'<g transform="translate(328 268) scale(2.6)" fill="none" stroke="{BRASS}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">{ICONS["car"]}</g>'
           f'</svg>')
    route = (f'<div style="{A} left: 40px; right: 40px; top: 960px; display: flex; align-items: center; justify-content: center; gap: 18px; '
             f'font-size: 26px; line-height: 32px; font-weight: 650; letter-spacing: 0.12em; {CAPS} font-stretch: 112%">'
             f'{icon(ICONS["circle"], 30, "rgba(247,245,240,0.6)", 2)}<span style="color: rgba(247,245,240,0.7)">Old address</span>'
             f'<span style="display: block; width: 120px; border-top: 3px dashed {BRASS}"></span>'
             f'{icon(ICONS["mappin"], 34, BRASS, 2)}<span style="color: {BRASS}">New address</span></div>')
    return "\n".join([
        logo(44, 280),
        headline(170, [("Moving in 2027?", BONE), ("Your rate moves too.", BRASS)], 58, 72),
        body(366, "Where you live helps set your auto and home rates.", 30, 38, 620, BONE, 960),
        body(410, "Tell us before you move and we&#39;ll shop it for the new place.", 26, 34, 450, SOFT, 960),
        box, route,
        body(1070, "Licensed in 14 states. We&#39;ll quote your new address free.", 28, 36, 600, BONE, 960),
    ])


def new_driver():
    pill = lambda y: f'<rect x="96" y="{y}" width="92" height="18" rx="9"></rect>'
    key = (f'<svg aria-hidden="true" viewBox="0 0 760 460" width="760" height="460" style="{A} left: 95px; top: 520px; display: block; overflow: visible">'
           f'<g transform="translate(250 150) rotate(-18)">'
           f'<g fill="none" stroke="{BRASS}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round">'
           f'<circle cx="-40" cy="80" r="74"></circle>'                                        # key ring
           f'<rect x="0" y="0" width="240" height="160" rx="58" fill="#1A1915"></rect>'       # fob
           f'<circle cx="44" cy="80" r="15"></circle>'                                         # ring hole
           f'{pill(38)}{pill(71)}{pill(104)}'                                                  # three buttons, stacked
           f'<path d="M240 58 L470 58 L470 102 L440 102 L428 118 L410 102 L388 118 L370 102 L240 102"></path>'  # blade with teeth
           f'<path d="M260 80 L450 80" stroke-width="3" stroke="rgba(194,162,76,0.55)"></path>'  # blade groove
           f'</g>'
           f'<path d="M-62 150 L-72 196" stroke="{BRASS}" stroke-width="4"></path>'
           f'<g transform="rotate(14 -80 260)"><rect x="-140" y="190" width="120" height="160" fill="{PAPER}"></rect>'
           f'<circle cx="-80" cy="210" r="8" fill="{ONYX}"></circle>'
           f'<text x="-80" y="256" text-anchor="middle" font-family="Archivo" font-size="19" font-weight="750" letter-spacing="2" fill="{ONYX}" style="font-stretch: 125%">DRIVER</text>'
           f'<text x="-80" y="318" text-anchor="middle" font-family="Archivo" font-size="52" font-weight="750" fill="{BRASS_DEEP}" style="font-stretch: 112%">2</text></g>'
           f'</g></svg>')
    return "\n".join([
        logo(44, 280),
        headline(170, [("New driver", BONE), ("in the house?", BRASS)], 84, 94),
        body(384, "Adding a driver changes your auto policy.", 32, 40, 620, BONE, 960),
        body(430, "Have us shop the whole policy before you add them.", 26, 34, 450, SOFT, 960),
        key,
        body(1070, "One review for every driver and every car.", 30, 38, 620, BONE, 960),
    ])


def bound():
    sheet = lambda left, top, rot, shade: f'<div style="{A} left: {left}px; top: {top}px; width: 380px; height: 400px; background: {shade}; transform: rotate({rot}deg); box-shadow: 0 20px 50px rgba(0,0,0,0.5)"></div>'
    front = (f'<div style="{A} left: 350px; top: 462px; width: 380px; height: 410px; box-sizing: border-box; padding: 38px 40px 0; background: {PAPER}; '
             f'transform: rotate(-2deg); box-shadow: 0 30px 70px rgba(0,0,0,0.6); display: flex; flex-direction: column; gap: 22px; text-align: left">'
             f'<div style="font-size: 20px; line-height: 24px; font-weight: 700; letter-spacing: 0.12em; color: {ONYX}; {CAPS}">Policy</div>'
             f'<div style="height: 2px; background: {ONYX}; flex: none"></div>{skel("Named insured", [68])}{skel("Effective date", [46])}{skel("Coverages", [84, 66])}</div>')
    stat = lambda x, n, label: (f'<div style="{A} left: {x - 200}px; width: 400px; top: 960px; display: flex; flex-direction: column; align-items: center; gap: 8px">'
                                f'<div style="font-size: 92px; line-height: 92px; font-weight: 600; font-stretch: 112%">{n}</div>'
                                f'<div style="font-size: 20px; line-height: 24px; font-weight: 650; letter-spacing: 0.14em; color: {BRASS}; {CAPS}">{label}</div></div>')
    return "\n".join([
        logo(44, 280),
        eyebrow(168, "The track record"),
        headline(210, [("$20M+ in policies", BONE), ("bound. Yours next?", BRASS)], 60, 74),
        body(392, "Combined record of our team. Send us your policy and we&#39;ll shop it free.", 26, 34, 450, SOFT, 960),
        sheet(300, 482, -9, "#24221D"), sheet(400, 474, 6, "#2E2B24"), front,
        stamp(500, 650, "Policy", "Bound", -14),
        stat(330, "5+", "Years of experience"), stat(750, "14", "States licensed"),
        f'<div style="{A} left: 539px; width: 2px; top: 968px; height: 120px; background: rgba(194,162,76,0.6)"></div>',
    ])


CONCEPTS = [
    ("HomeAuto", "Home-Auto", "Home and auto", home_auto, FINE),
    ("Moving", "Moving", "Moving in 2027", moving, FINE),
    ("NewDriver", "New-Driver", "New driver", new_driver, FINE),
    ("Bound", "Track-Record", "Track record bound", bound, FINE),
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



# Page for the Design canvas: boards placed in a 2-column grid on page "w51"; names carry the week so they never clash.
boards, order, files = {}, [], []
for i, (key, slug, title, fn, fine_text) in enumerate(CONCEPTS):
    y = i * 2160
    for kind, w, h, x, build in [("4x5", 1080, 1350, 0, feed), ("9x16", 1080, 1920, 1160, story)]:
        name = f"W51-{key}-{kind}.dc.html"
        open(f"{ROOT}/project/{name}", "w").write(page(f"{title} {kind.replace('x', ':')}", build(fn, fine_text), w, h))
        boards[name] = {"x": x, "y": y, "w": w, "h": h, "title": f"W51 {title} {kind.replace('x', ':')}", "page": "w51"}
        order.append(name); files.append([name, slug, w, h])
json.dump({"boards": boards, "order": order, "page": {"id": "w51", "name": "Week 51"},
           "notes": {"week51": {"x": 0, "y": -320, "text": "Week 51 graphics: 4:5 feed and 9:16 Stories/Reels", "kind": "title1", "maxW": 2240, "page": "w51"}}},
          open(f"{ROOT}/project/boards.json", "w"), indent=1)
json.dump(files, open(f"{ROOT}/files.json", "w"))
print("\n".join(f[0] for f in files))
