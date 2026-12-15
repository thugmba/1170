"""Session 5.2 diagrams: hub-and-spoke (Rule 1), before/after (Tunghai app), and value-or-trap quadrant.

Writes, for each diagram:
  assets/diagrams/session_5_2_<name>.html  (self-contained page with inline SVG)
  assets/session_5_2_<name>.png            (2x PNG used by 1170.md and the deck)
Colors and fonts follow the 1170 slide decks.
"""
import pathlib
import subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent
HTML_DIR = ROOT / "assets" / "diagrams"
PNG_DIR = ROOT / "assets"
CHROME = pathlib.Path.home() / ".cache/ms-playwright/chromium-1243/chrome-linux64/chrome"

PAPER, INK, MUTED, SOFT, RULE = "#f8f5ef", "#172033", "#526174", "#8a94a3", "#c9c2b6"
RED, RED_T, GREEN, GREEN_T, WHITE = "#991b1b", "#fbf1f0", "#2f6b47", "#f1f7f2", "#ffffff"
SANS, SERIF = "Arial, Helvetica, sans-serif", "'Times New Roman', Times, serif"
W = 1200


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def text(x, y, t, size=16, weight=400, fill=INK, anchor="middle", family=SANS, italic=False, spacing=0):
    st = ' font-style="italic"' if italic else ""
    ls = f' letter-spacing="{spacing}"' if spacing else ""
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{family}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}"{st}{ls}>{esc(t)}</text>')


def eyebrow(x, y, t, fill=MUTED, anchor="start", size=13):
    return text(x, y, t.upper(), size=size, weight=700, fill=fill, anchor=anchor, spacing="0.12em")


def node(x, y, w, h, name, sub=None, fill=WHITE, stroke=INK, sw=2, dash=None, nfill=INK, sfill=MUTED,
         nsize=20, ssize=15):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{PAPER}"/>',
           f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>']
    cx = x + w / 2
    subs = sub if isinstance(sub, list) else ([sub] if sub else [])
    total = nsize + len(subs) * (ssize + 6)
    ty = y + h / 2 - total / 2 + nsize * 0.8
    out.append(text(cx, ty, name, size=nsize, weight=700, fill=nfill))
    for i, s in enumerate(subs):
        out.append(text(cx, ty + (i + 1) * (ssize + 6) + 2, s, size=ssize, fill=sfill))
    return "".join(out)


def line(x1, y1, x2, y2, color=MUTED, sw=2.5, dash=None, marker=None, start=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    m = f' marker-end="url(#{marker})"' if marker else ""
    s = f' marker-start="url(#{start})"' if start else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{sw}"{d}{m}{s}/>'


def path(d, color=MUTED, sw=2.5, dash=None, marker=None):
    ds = f' stroke-dasharray="{dash}"' if dash else ""
    m = f' marker-end="url(#{marker})"' if marker else ""
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{sw}"{ds}{m}/>'


def defs():
    def mk(i, c):
        return (f'<marker id="{i}" markerWidth="10" markerHeight="8" refX="9" refY="4" orient="auto-start-reverse">'
                f'<polygon points="0 0, 10 4, 0 8" fill="{c}"/></marker>')
    return "<defs>" + mk("a-ink", INK) + mk("a-muted", MUTED) + mk("a-red", RED) + mk("a-green", GREEN) + "</defs>"


def legend(y, items):
    """items: list of (kind, color, label); kind in box/dash/dot/ring/line."""
    out = [line(40, y - 26, W - 40, y - 26, RULE, 1)]
    x = 40
    for kind, c, lab in items:
        if kind == "box":
            out.append(f'<rect x="{x}" y="{y - 10}" width="26" height="18" rx="4" fill="{c[1]}" stroke="{c[0]}" stroke-width="2"/>')
        elif kind == "dash":
            out.append(f'<rect x="{x}" y="{y - 10}" width="26" height="18" rx="4" fill="{WHITE}" stroke="{c}" stroke-width="2" stroke-dasharray="5 4"/>')
        elif kind == "dot":
            out.append(f'<circle cx="{x + 13}" cy="{y - 1}" r="8" fill="{c}"/>')
        elif kind == "ring":
            out.append(f'<circle cx="{x + 13}" cy="{y - 1}" r="9" fill="{WHITE}" stroke="{c}" stroke-width="3"/>')
        elif kind == "line":
            out.append(line(x, y - 1, x + 30, y - 1, c[0], 3, c[1]))
        out.append(text(x + 38, y + 5, lab, size=15, fill=MUTED, anchor="start"))
        x += 38 + len(lab) * 7.6 + 36
    return "".join(out)


def svg(slug, h, title, desc, body):
    return (f'<svg viewBox="0 0 {W} {h}" width="{W}" height="{h}" xmlns="http://www.w3.org/2000/svg" role="img" '
            f'aria-labelledby="{slug}-title {slug}-desc"><title id="{slug}-title">{esc(title)}</title>'
            f'<desc id="{slug}-desc">{esc(desc)}</desc>{defs()}'
            f'<rect width="100%" height="100%" fill="{PAPER}"/>{body}</svg>')


# ---------- 1. Hub and spoke: Apple's own products, better together ----------
def hub_spoke():
    b = []
    # ecosystem boundary
    b.append(f'<rect x="30" y="30" width="900" height="610" rx="10" fill="none" stroke="{INK}" stroke-width="1.5" stroke-dasharray="8 6"/>')
    b.append(eyebrow(52, 62, "Apple's own ecosystem: one account, one set of data"))
    hub = (360, 270, 240, 160)
    hx, hy, hw, hh = hub
    # spokes first
    b.append(line(480, 168, 480, hy, INK))                    # iPhone (top)
    b.append(line(480, hy + hh, 480, 540, INK))               # Services (bottom)
    for yy in (300, 400):
        b.append(line(270, yy, hx, yy, INK))                   # Mac, iPad (left)
        b.append(line(hx + hw, yy, 690, yy, INK))              # Watch, AirPods (right)
    # outside: another company's product, blocked
    b.append(line(900, 300, 966, 300, RED, 2.5, "6 5"))
    b.append(f'<circle cx="933" cy="300" r="13" fill="{PAPER}" stroke="{RED}" stroke-width="2.5"/>')
    b.append(line(927, 294, 939, 306, RED, 2.5) + line(939, 294, 927, 306, RED, 2.5))
    # nodes
    b.append(node(hx, hy, hw, hh, "One Apple account", ["+ iCloud", "photos · messages · files"],
                  fill=RED_T, stroke=RED, sw=3, nfill=RED, nsize=22, ssize=16))
    b.append(node(375, 84, 210, 84, "iPhone", "photos on every device"))
    b.append(node(60, 262, 210, 76, "Mac", "unlocks with the Watch"))
    b.append(node(60, 362, 210, 76, "iPad", "opens your iCloud files"))
    b.append(node(690, 262, 210, 76, "Apple Watch", "needs an iPhone"))
    b.append(node(690, 362, 210, 76, "AirPods", "switch by themselves"))
    b.append(node(375, 540, 210, 84, "Services", "App Store · iCloud"))
    b.append(node(966, 250, 210, 100, "Android phone", ["another company's", "not part of Rule 1"],
                  fill="#eeeae2", stroke=SOFT, dash="6 5", nfill=MUTED, sfill=SOFT, nsize=18, ssize=15))
    b.append(text(1071, 390, "An Apple Watch does", size=15, fill=RED, italic=True, family=SERIF))
    b.append(text(1071, 410, "not work with it.", size=15, fill=RED, italic=True, family=SERIF))
    b.append(text(1071, 470, "Each product has a job", size=17, fill=INK, italic=True, family=SERIF))
    b.append(text(1071, 492, "for the others: the Watch", size=17, fill=INK, italic=True, family=SERIF))
    b.append(text(1071, 514, "unlocks the Mac and iPhone.", size=17, fill=INK, italic=True, family=SERIF))
    b.append(legend(690, [("box", (RED, RED_T), "Shared account and data"),
                          ("box", (INK, WHITE), "The company's own product"),
                          ("dash", SOFT, "Another company's product")]))
    return svg("hub", 710, "Rule 1: your own products, better together",
               "Apple's iPhone, Mac, iPad, Apple Watch, AirPods, and services all connect to one Apple account and iCloud; another company's phone sits outside.",
               "".join(b))


# ---------- 2. Before / after: Tunghai app ----------
def before_after():
    b = []
    ys = (130, 230, 330, 430)
    # panels
    for x0, col, tint, lab in ((30, RED, RED_T, "Today: four separate tools"),
                               (630, GREEN, GREEN_T, "An idea: one Tunghai app")):
        b.append(f'<rect x="{x0}" y="30" width="540" height="530" rx="10" fill="{WHITE}" stroke="{RULE}" stroke-width="1.5"/>')
        b.append(f'<rect x="{x0}" y="30" width="540" height="44" rx="10" fill="{tint}"/>')
        b.append(eyebrow(x0 + 22, 59, lab, fill=col, size=14))
    # LEFT: student -> four tools
    for y in ys:
        b.append(line(170, y + 35, 300, y + 35, RED, 2.5, marker="a-red"))
    b.append(node(50, 110, 120, 380, "Student", None, nsize=20))
    tools = [("Library app", "1K+ downloads · 2016"),
             ("Library website", "search on a laptop"),
             ("iLearn", "course readings"),
             ("Plastic student card", "to enter the library")]
    for y, (n, s) in zip(ys, tools):
        b.append(node(300, y, 250, 70, n, s, nsize=18, ssize=15))
    b.append(text(300, 535, "4 tools · log in again and again", size=19, weight=700, fill=RED))
    # RIGHT: student -> Tunghai app -> four results
    b.append(line(750, 295, 800, 295, GREEN, 3, marker="a-green"))
    b.append(text(775, 278, "1 tap", size=15, weight=700, fill=GREEN))
    for y in ys:
        b.append(line(960, y + 35, 1010, y + 35, GREEN, 2.5, marker="a-green"))
    b.append(node(650, 255, 100, 80, "Student", None, nsize=18))
    b.append(node(800, 110, 160, 380, "Tunghai app", ["one account"], fill=GREEN_T, stroke=GREEN, sw=3,
                  nfill=GREEN, nsize=21, ssize=16))
    res = [("Reading list", "books on the shelf"), ("Due-date alert", "renew in one tap"),
           ("Gate opens", "phone = student ID"), ("Lunch ordered", "before class")]
    for y, (n, s) in zip(ys, res):
        b.append(node(1010, y, 150, 70, n, s, nsize=17, ssize=14))
    b.append(text(900, 535, "1 app · 1 tap · records in one place", size=19, weight=700, fill=GREEN))
    b.append(text(W / 2, 600, "The website and the plastic card still work. Students switch because it is faster, not because they must.",
                  size=19, fill=INK, italic=True, family=SERIF))
    return svg("beforeafter", 630, "The Tunghai app: before and after joining the services",
               "Today a student uses four separate campus tools; in one Tunghai app, reading lists, due-date alerts, the library gate, and lunch orders work together.",
               "".join(b))


# ---------- 3. Quadrant: value or trap ----------
def quadrant():
    b = []
    cx, cy = 600, 340
    # quadrant tints for the two named lock-ins
    b.append(f'<rect x="604" y="84" width="426" height="252" fill="{GREEN_T}"/>')
    b.append(f'<rect x="604" y="344" width="426" height="252" fill="{RED_T}"/>')
    # axes
    b.append(line(190, cy, 1010, cy, INK, 1.5, marker="a-ink", start="a-ink"))
    b.append(line(cx, 100, cx, 580, INK, 1.5, marker="a-ink", start="a-ink"))
    b.append(eyebrow(180, cy + 5, "Easy to leave", fill=INK, anchor="end"))
    b.append(eyebrow(1020, cy + 5, "Hard to leave", fill=INK, anchor="start"))
    b.append(eyebrow(cx, 86, "High value for the customer", fill=INK, anchor="middle"))
    b.append(eyebrow(cx, 606, "Low value for the customer", fill=INK, anchor="middle"))
    # quadrant names
    b.append(text(200, 120, "FREE CHOICE", size=20, weight=700, fill=MUTED, anchor="start"))
    b.append(text(1018, 120, "LOCK-IN BY VALUE", size=22, weight=700, fill=GREEN, anchor="end"))
    b.append(text(200, 572, "NO REASON TO STAY", size=20, weight=700, fill=MUTED, anchor="start"))
    b.append(text(1018, 572, "LOCK-IN BY TRAP", size=22, weight=700, fill=RED, anchor="end"))
    # paths from the library app today
    sx, sy = 330, 470
    b.append(path(f"M{sx},{sy - 12} L{sx},258 Q{sx},250 {sx + 8},250 L{800},250", GREEN, 3.5, marker="a-green"))
    b.append(line(sx + 12, sy, 700, sy, RED, 3.5, "9 6", marker="a-red"))
    b.append(text(sx + 14, 404, "JOIN THE SERVICES", size=14, weight=700, fill=GREEN, anchor="start"))
    b.append(text(470, 236, "STAY BY CHOICE", size=14, weight=700, fill=GREEN))
    b.append(text(520, 457, "FORCE IT", size=14, weight=700, fill=RED))
    # real-company dots
    def dot(x, y, lab, c, anchor="start", dx=14, dy=6, sub=None):
        o = f'<circle cx="{x}" cy="{y}" r="8" fill="{c}"/>' + text(x + (dx if anchor == "start" else -dx), y + dy, lab, size=16,
                                                                  fill=INK, anchor=anchor)
        if sub:
            o += text(x + (dx if anchor == "start" else -dx), y + dy + 19, sub, size=14, fill=MUTED, anchor=anchor)
        return o
    b.append(dot(930, 170, "Apple Watch + iPhone", GREEN, anchor="end"))
    b.append(dot(740, 196, "Starbucks Rewards", GREEN, anchor="start"))
    b.append(dot(300, 170, "Google account", SOFT, sub="works on any phone"))
    b.append(dot(420, 300, "Music app with", SOFT, sub="playlist export"))
    b.append(dot(930, 410, "HP ink block, 2016", RED, anchor="end"))
    b.append(dot(930, 520, "Amazon Prime: hard to cancel", RED, anchor="end"))
    # library app rings
    def ring(x, y, c, lab, sub, anchor="start", dx=16, dy=-14):
        return (f'<circle cx="{x}" cy="{y}" r="12" fill="{WHITE}" stroke="{c}" stroke-width="4"/>'
                + text(x + (dx if anchor == "start" else -dx), y + dy, lab, size=17, weight=700, fill=c, anchor=anchor)
                + text(x + (dx if anchor == "start" else -dx), y + dy + 20, sub, size=14, fill=MUTED, anchor=anchor))
    b.append(ring(sx, sy, INK, "Library app today", "1K+ downloads; updated 2016", dx=16, dy=30))
    b.append(ring(812, 250, GREEN, "One Tunghai app", "services joined: the goal", dx=16, dy=-16))
    b.append(ring(712, 470, RED, "Teammate's quick fix", "app only; double late fines", dx=16, dy=-22))
    b.append(legend(680, [("dot", GREEN, "Lock-in by value"), ("dot", RED, "Lock-in by trap"),
                          ("dot", SOFT, "Easy to leave"), ("ring", INK, "Tunghai app")]))
    return svg("quadrant", 700, "Value or trap: where does a company keep its customers?",
               "Companies placed by value for the customer and how hard it is to leave; the library app can move to lock-in by value by joining Tunghai services, or to lock-in by trap by forcing students.",
               "".join(b))


# ---------- 4. Timelines: "What happened" for each real case ----------
TIMELINES = [
    ("tl_apple_watch", "Your call 1 · Apple Watch", 2015.0, 2027.0, GREEN, [
        (2015.31, "Apr 2015", ["Apple Watch launches.", "It works only with an iPhone."], False),
        (2016.72, "Sep 2016", ["macOS Sierra: the watch", "unlocks the owner's Mac."], False),
        (2021.32, "Apr 2021", ["iOS 14.5: the watch unlocks the", "iPhone when you wear a mask."], False),
        (2026.9, "Today", ["An Apple Watch still", "needs an iPhone."], True)]),
    ("tl_microsoft", "Your call 2 · Microsoft Office", 2012.5, 2026.3, GREEN, [
        (2013.08, "Jan 2013", ["Office 365 Home Premium:", "$99.99 a year. Box still sold."], False),
        (2020.3, "Apr 2020", ["Renamed", "Microsoft 365."], False),
        (2024.5, "Jun 2024", ["82.4 million", "consumer subscribers."], False),
        (2025.5, "Jun 2025", ["89.0 million subscribers", "pay every year."], True)]),
    ("tl_hp", "Your call 3 · HP printers", 2016.5, 2020.2, RED, [
        (2016.72, "Sep 2016", ["Other cartridges stop working. Two weeks", "later, HP says sorry and promises a fix."], False),
        (2018.73, "Sep 2018", ["$1.5 million U.S. settlement;", "HP stops the block."], True),
        (2019.9, "Nov 2019", ["Checks go out", "to customers."], False)]),
    ("tl_eu_apple", "Your call 4 · Apple and music apps", 2018.8, 2024.8, RED, [
        (2019.2, "Mar 2019", ["Spotify complains to the", "European Commission."], False),
        (2021.33, "Apr 2021", ["The Commission sends", "formal objections."], False),
        (2023.16, "Feb 2023", ["It focuses on the rule:", "no word about cheaper prices."], False),
        (2024.17, "Mar 2024", ["Fine of more than €1.8 billion;", "Apple must drop the rule."], True)]),
    ("tl_amazon", "Bad point 2 · Amazon Prime", 2020.7, 2026.2, RED, [
        (2021.0, "2021", ["The FTC starts looking at Prime", "sign-up and cancelling."], False),
        (2023.47, "Jun 2023", ["The FTC sues Amazon:", "cancelling Prime is too hard."], False),
        (2025.73, "Sep 2025", ["Day 4 of the trial: $2.5 billion;", "cancel as easily as joining."], True)]),
]


def timeline(slug, eyebrow_t, t0, t1, color, events):
    H, y = 360, 190
    x0, x1 = 110, 1090
    X = lambda t: x0 + (t - t0) / (t1 - t0) * (x1 - x0)
    b = [eyebrow(40, 44, eyebrow_t + " · what happened", fill=color, size=14)]
    b.append(line(x0 - 30, y, x1 + 30, y, INK, 2, marker="a-ink"))
    ex = [X(t) for t, *_ in events]
    for yr in range(int(t0) + 1, int(t1) + 1):
        xx = X(yr)
        b.append(line(xx, y - 6, xx, y + 6, INK, 1.5))
        if all(abs(xx - e) > 22 for e in ex):
            b.append(text(xx, y + 26, str(yr), size=14, fill=SOFT))
    for k, ((t, date, lines, focal), xx) in enumerate(zip(events, ex)):
        up = k % 2 == 0
        c = color if focal else INK
        anchor = "start" if xx < 260 else ("end" if xx > 940 else "middle")
        tx = xx - 6 if anchor == "end" else (xx + 6 if anchor == "start" else xx)
        if anchor == "start":
            tx = xx - 6
        if up:
            b.append(line(xx, y - 8, xx, 136, c, 1.5))
            ys = [72, 98, 120]
        else:
            b.append(line(xx, y + 8, xx, 244, c, 1.5))
            ys = [266, 292, 314]
        b.append(text(tx, ys[0], date, size=17, weight=700, fill=c, anchor=anchor))
        for i, ln in enumerate(lines):
            b.append(text(tx, ys[1] + i * 22, ln, size=16, weight=700 if focal else 400, fill=c if focal else INK,
                          anchor=anchor))
        r = 10 if focal else 7
        b.append(f'<circle cx="{xx:.1f}" cy="{y}" r="{r}" fill="{c if focal else WHITE}" stroke="{c}" stroke-width="3"/>')
    return svg(slug, H, eyebrow_t, "Timeline of what happened: " + "; ".join(f"{d}: {' '.join(l)}" for _, d, l, _ in events),
               "".join(b)), H


def page(slug, eyebrow_t, title, s):
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(title)}</title>
<style>
  :root {{ --paper:{PAPER}; --ink:{INK}; --muted:{MUTED}; }}
  * {{ box-sizing:border-box; margin:0; padding:0; }}
  body {{ background:var(--paper); color:var(--ink); font-family:{SANS}; padding:2.5rem 1rem; }}
  .frame {{ max-width:{W}px; margin:0 auto; }}
  .eyebrow {{ font-size:.75rem; font-weight:700; letter-spacing:.14em; text-transform:uppercase; color:var(--muted); margin-bottom:.4rem; }}
  h1 {{ font-family:{SERIF}; font-weight:400; font-size:2rem; margin-bottom:1.2rem; }}
  .diagram-container {{ width:100%; overflow-x:auto; }}
  svg {{ width:100%; min-width:{W}px; height:auto; display:block; }}
  @media print {{ .diagram-container {{ overflow-x:visible; }} svg {{ min-width:0; }} }}
</style></head><body><div class="frame">
<p class="eyebrow">{esc(eyebrow_t)}</p><h1>{esc(title)}</h1>
<div class="diagram-container">{s}</div></div></body></html>
"""


def bare(s, h):
    return (f'<!DOCTYPE html><html><head><meta charset="UTF-8"><style>html,body{{margin:0;padding:0;background:{PAPER};}}'
            f'svg{{display:block;width:{W}px;height:{h}px;}}</style></head><body>{s}</body></html>')


def main():
    HTML_DIR.mkdir(parents=True, exist_ok=True)
    tmp = HTML_DIR / "_render.html"
    items = [("hub_spoke", "Hub and spoke · Session 5.2", "Rule 1: your own products, better together", hub_spoke(), 710),
             ("before_after", "Before and after · Session 5.2", "The Tunghai app: before and after joining the services", before_after(), 630),
             ("value_trap", "Quadrant · Session 5.2", "Value or trap: where does a company keep its customers?", quadrant(), 700)]
    for slug, eb, t0, t1, col, ev in TIMELINES:
        sv, h = timeline(slug, eb, t0, t1, col, ev)
        items.append((slug, "Timeline · Session 5.2", eb + ": what happened", sv, h))
    for name, eb, title, s, h in items:
        (HTML_DIR / f"session_5_2_{name}.html").write_text(page(name, eb, title, s), encoding="utf-8")
        tmp.write_text(bare(s, h), encoding="utf-8")
        png = PNG_DIR / f"session_5_2_{name}.png"
        subprocess.run([str(CHROME), "--headless", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                        f"--window-size={W},{h}", "--force-device-scale-factor=2",
                        f"--screenshot={png}", tmp.as_uri()], check=True, capture_output=True)
        print("wrote", png.relative_to(ROOT))
    tmp.unlink()


if __name__ == "__main__":
    main()
