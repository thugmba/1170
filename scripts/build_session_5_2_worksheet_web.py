"""Build the Session 5.2 worksheet as a web form.

Students fill it in on the web page, click "Save as PDF", and upload the PDF to iLearn.
Answers are kept in the browser (localStorage) while they work.
Output: worksheets/session_5_2_worksheet.html
"""
from html import escape
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "worksheets" / "session_5_2_worksheet.html"
TAG = "LockIn"            # file name: StudentID_FirstName_LockIn.pdf
STORE = "ws_5_2"          # localStorage key prefix
# slide numbers written by build_session_5_2_deck.py (build the deck first)
REF = json.loads((ROOT / "slides" / "session_5_2_refs.json").read_text(encoding="utf-8"))

_n = 0


def key(name=None):
    global _n
    _n += 1
    return name or f"f{_n}"


def ta(k, ph="", rows=2):
    return (f'<textarea data-k="{k}" rows="{rows}" placeholder="{escape(ph)}"></textarea>'
            f'<div class="pv"></div>')


def radios(k, options):
    items = "".join(
        f'<label class="opt"><input type="radio" name="{k}" data-k="{k}" value="{escape(o)}">'
        f'<span>{escape(o)}</span></label>' for o in options)
    return f'<div class="opts">{items}</div>'


def look(where, use=None):
    s = f'<p class="look"><b>Look at:</b> lecture {where}'
    if use:
        s += f' &middot; <b>Use:</b> {use}'
    return s + "</p>"


def do(text):
    return f'<p class="do"><span class="arrow">&#9654;</span> {text}</p>'


def table(cols, rows, example=None, widths=None):
    """cols: header labels. rows: list of (row label or None, [cell html...]).
    example: list of example cell texts (first cell = label)."""
    cg = ""
    if widths:
        cg = "<colgroup>" + "".join(f'<col style="width:{w}%">' for w in widths) + "</colgroup>"
    h = "<tr>" + "".join(f"<th>{c}</th>" for c in cols) + "</tr>"
    body = ""
    if example:
        body += '<tr class="ex">' + "".join(
            f'<td data-l="{escape(cols[i])}">{"<i>Example</i><br>" if i == 0 else ""}{e}</td>'
            for i, e in enumerate(example)) + "</tr>"
    for label, cells in rows:
        tds = ""
        if label is not None:
            tds += f'<td class="lab" data-l="{escape(cols[0])}">{label}</td>'
        off = 1 if label is not None else 0
        tds += "".join(f'<td data-l="{escape(cols[i + off])}">{c}</td>' for i, c in enumerate(cells))
        body += f"<tr>{tds}</tr>"
    return f'<table class="grid">{cg}<thead>{h}</thead><tbody>{body}</tbody></table>'


def disc_rows(prefix, n_cols, labels=("My idea 1", "My idea 2", "From my partner 1", "From my partner 2"), phs=None):
    rows = []
    for i, lab in enumerate(labels):
        cells = [ta(f"{prefix}_{i}_{c}", (phs or [""] * n_cols)[c]) for c in range(n_cols)]
        rows.append((lab, cells))
    return rows


def steps(mine):
    return (do(f"<b>Alone (3 min):</b> write your own two {mine} in the <b>My idea</b> rows.")
            + do("<b>Pair (5 min):</b> explain yours to the classmate next to you and listen to theirs. "
                 "Write your partner's <b>different</b> ideas in the <b>From my partner</b> rows.")
            + do("<b>Class (2 min):</b> some students present from their own worksheet."))

# Good-habit badges: earned for quality, not speed. Checked in the browser (see the script below).
BADGES = [
    ("starter", "Ice Breaker", "In Part 1, fill in both tables: your campus day and the service you cannot leave.", (1,)),
    ("listener", "Good Listener", "In Parts 2, 3, and 6, fill in at least one <b>From my partner</b> row.", (2, 3, 6)),
    ("wheel", "Lock-in Mapper", "In Part 4, write three things you would lose and mark each one value or trap.", (4,)),
    ("decider", "Decision Maker", "In Part 5, choose A or B and write a reason for all four choices.", (5,)),
    ("arrow", "Trap Spotter", "In Part 7, write why customers stay and choose value or trap for all four moves.", (7,)),
    ("fixer", "Plan Fixer", "In Part 8, judge all six points (good or bad, and the rule), fix every bad point, "
              "and finish the warning with no [bracket] left.", (8,)),
    ("memo", "Memo Writer", "In Part 9, write all three memo bullets with no [bracket] left.", (9,)),
]


def badge_hint(no):
    return "".join(f'<p class="bhint noprint" data-b="{bid}"><span class="bico">&#9733;</span> '
                   f'<b>Badge: {name}</b> &middot; {cond} <span class="bstate">Not yet</span></p>'
                   for bid, name, cond, parts in BADGES if no in parts)


def part(no, title, minutes, body, cls=""):
    return (f'<section class="part {cls}" id="part{no}"><h2><span class="pno">Part {no}</span> {title}'
            f' <span class="min">{minutes}</span></h2>{badge_hint(no)}{body}</section>')


RULES_LINE = ('<p class="look"><b>The four rules:</b> Rule 1 better together &middot; Rule 2 a monthly habit &middot; '
              'Rule 3 value, not traps &middot; Rule 4 fair to partners</p>')
P = []

# ---------- Part 1 ----------
P.append(part(1, "Warm-up: your campus day, and the service you cannot leave", "alone, 8 min",
    look(REF["1"])
    + do("List every card and app you use on campus in one normal day. Write the <b>most annoying</b> one, and why. "
         "You will use this in Part 2.")
    + table(["", "Cards and apps I use on campus", "The most annoying one, and why"],
            [("My answer", [ta("p1_day", "", 2), ta("p1_annoy", "", 2)])],
            example=["", "Student card, EasyCard, LINE Pay, iLearn, library website",
                     "The library website: I log in again every time I book a seat."],
            widths=[16, 40, 44])
    + do("Name the phone, app, or service you would find <b>hardest to leave</b>. Write what keeps you there, "
         "and what you would lose if you left. You will use this again in Part 4.")
    + table(["", "Service", "What keeps me there", "What I would lose if I left"],
            [("My answer", [ta("p1_svc", "Name", 2), ta("p1_keep", "", 2), ta("p1_lose", "", 2)])],
            example=["", "iPhone", "My photos are in iCloud, and my AirPods switch to my MacBook by themselves.",
                     "The apps I paid for and my iMessage chats, which do not move to Android."],
            widths=[14, 16, 35, 35])))

# ---------- Part 2 ----------
P.append(part(2, "Discussion 1: Why do students not use the library app?", "pair, 10 min",
    look(REF["2"], "what you saw when you tried the app, and your most annoying card or app in Part 1")
    + do("The library app <b>東海大學圖書館</b> is real: 1K+ downloads on Google Play, last updated in 2016. Try it before you write.")
    + do("Think as a <b>student user</b>. Write two <b>different kinds</b> of problems: convenience, my records, money, or freedom.")
    + steps("problems")
    + table(["", "My problem as a student", "Side (convenience, my records, money, freedom)"],
            disc_rows("p2", 2),
            example=["", "I already search on the library website on my laptop, so I never needed an app.", "Convenience"],
            widths=[16, 56, 28])))

# ---------- Part 3 ----------
P.append(part(3, "Discussion 2: What would make you stay, by your own choice?", "pair, 10 min",
    look(REF["3"], "your two problems from Part 2")
    + do("Fix each problem by <b>connecting two Tunghai services in one app</b> so they work together (library, iLearn, student ID, lunch). "
         "Then answer honestly: would you stay <b>by choice</b>?")
    + steps("fixes")
    + table(["", "My problem (from Part 2)", "My fix: which two services work together", "What I get", "Would I stay by choice? Why?"],
            disc_rows("p3", 4),
            example=["", "I find my readings in iLearn, then search the library again.",
                     "iLearn + library: each reading list shows which books are on the shelf and reserves one in one tap.",
                     "I save 10 minutes before every report.", "Yes: it is simply faster."],
            widths=[13, 21, 28, 17, 21])))

# ---------- Part 4 ----------
P.append(part(4, "Map your own lock-in", "alone, 3 min",
    look(REF["4"], "the service you cannot leave in Part 1")
    + do("Write <b>three things</b> you would lose if you left that service. Mark each one <b>value</b> "
         "(a benefit you enjoy) or <b>trap</b> (a punishment for leaving).")
    + table(["", "What I would lose if I left", "Value or trap?"],
            [(f"Loss {i + 1}", [ta(f"p4_l{i}", "", 2), radios(f"p4_l{i}_vt", ["Value", "Trap"])]) for i in range(3)],
            example=["", "My photos appear on my MacBook by themselves. / The apps I paid for cannot move to Android.",
                     "Value / Trap"],
            widths=[14, 64, 22])))

# ---------- Part 5 ----------
CALLS = [
    ("Rule 1", "Apple Watch, 2015", "A: make it work with Android phones too. B: make it work only with an iPhone, and make the two work closely together."),
    ("Rule 2", "Microsoft Office, 2013", "A: keep selling Office once, in a box. B: a yearly plan ($99.99) with online storage, on up to five computers."),
    ("Rule 3", "HP printers, 2016", "A: an update that makes other companies' cartridges stop working. B: keep accepting them; win with better ink."),
    ("Rule 4", "Apple and music apps", "Apple takes up to 30% of what users pay inside an app, so music apps are cheaper on their websites. A: Apple keeps its rule: the app may not tell users this. B: drop the rule."),
]
P.append(part(5, "Your call (= your choice): four real choices", "alone, before each rule is shown",
    look(REF["5"])
    + do("Before the answer is shown, choose <b>A</b> or <b>B</b>, raise your hand, and write one reason.")
    + do("Any choice is fine. A good reason uses the rule.")
    + table(["Rule", "Company", "The choice", "My choice", "My reason"],
            [(f"<b>{r}</b>", [c, escape(t), radios(f"p5_{i}", ["A", "B"]), ta(f"p5_{i}_why", "", 2)])
             for i, (r, c, t) in enumerate(CALLS)],
            widths=[9, 14, 33, 11, 33])))

# ---------- Part 6 ----------
P.append(part(6, "Discussion 3: One Tunghai app, good and bad points", "pair, 10 min",
    look(REF["6"], "Parts 2 and 3. You will use this in Part 9.") + RULES_LINE
    + do("What would make students stay with one Tunghai app <b>by choice</b> (good point)? "
         "What would make them feel <b>trapped or angry</b> (bad point)?")
    + do("<b>Alone (3 min):</b> write one good point and one bad point of your own in the <b>My</b> rows.")
    + do("<b>Pair (5 min):</b> explain yours and listen to your partner's. "
         "Write your partner's <b>different</b> points in the <b>From my partner</b> rows.")
    + do("<b>Class (2 min):</b> some students present from their own worksheet.")
    + do("For the similar company, choose one from the lecture, for example Apple, Starbucks, Microsoft, HP, or Amazon Prime.")
    + table(["", "Good or bad point", "A similar company", "The rule that makes it work (good point) or would stop it (bad point)"],
            disc_rows("p6", 3, labels=("My good point", "My bad point", "From my partner 1", "From my partner 2")),
            example=["", "Bad point: students who do not use the app pay double late fines, so they feel trapped.",
                     "Amazon Prime: hard to leave, and the FTC stepped in.",
                     "Rule 3: the same fines for everyone; win students with reminders."],
            widths=[15, 35, 24, 26])))

# ---------- Part 7 ----------
MOVES = [
    "(a) Photos taken on a company's phone appear on the same company's laptop automatically",
    "(b) A gym charges $200 to cancel a membership",
    "(c) A coffee app gives stars that customers trade for free drinks",
    "(d) A cloud storage company hides the \"delete account\" button behind 12 steps",
]
P.append(part(7, "Exercise 1: Value or trap?", "alone, 10 min",
    look(REF["7"])
    + do("For each move, write <b>why customers stay</b>. Then choose <b>Value</b> or <b>Trap</b>. "
         "Ask: if leaving were easy, would the customer still stay?")
    + table(["Move", "Why do customers stay?", "Value or trap?"],
            [(escape(a), [ta(f"p7_{i}", "", 2), radios(f"p7_{i}_sw", ["Value", "Trap"])]) for i, a in enumerate(MOVES)],
            example=["A music app lets users export their playlists to other apps",
                     "Leaving is easy, so users stay only because they like the app", "Value"],
            widths=[38, 42, 20])))

# ---------- Part 8 ----------
PLAN = [
    "1. One GymPal app that books classes, opens the gym door, and records each workout from GymPal's machines.",
    "2. To cancel, members must come to the front desk in person and fill in a paper form.",
    "3. A $3-a-month plan with training videos chosen from each member's own workout records.",
    "4. Members cannot download their workout history or move it to another app.",
    "5. Smoothie shops inside the gyms must pay GymPal 40% of each sale and may not tell members about their own cheaper app.",
    "6. Other workout apps can read a member's records, with the member's permission, for a small, clear fee.",
]
P.append(part(8, "Exercise 2: Fix GymPal's lock-in plan", "alone, 20 min",
    look(REF["8"], "Tools 1 to 3")
    + do("GymPal is an <b>imagined company</b>.") + RULES_LINE
    + do("<b>Step 1:</b> for each plan point, choose good or bad and the rule. Write a fix <b>only if it is bad</b>.")
    + table(["Plan point", "Good or bad?", "Which rule? (Rule 1 to 4)", "My fix (only if bad)"],
            [(escape(p), [radios(f"p8_{i}_gb", ["Good", "Bad"]), radios(f"p8_{i}_r", ["1", "2", "3", "4"]), ta(f"p8_{i}_fix", "", 2)])
             for i, p in enumerate(PLAN)],
            example=["A music app: playlists cannot be moved to other apps",
                     "Bad", "3", "Let users export playlists, and keep them with better song suggestions."],
            widths=[34, 12, 18, 36])
    + '<div class="keep">' + do("<b>Step 2: warn the CEO.</b> Use the grey sentence as a model. Write your own sentence and replace every [bracket].")
    + '<p class="tpl">The most dangerous point is [number], because [what could happen to members or partners]. '
      'It breaks [rule], so we should [your fix].</p>'
    + ta("p8_warn", "The most dangerous point is ...", 4) + "</div>"))

# ---------- Part 9 ----------
MEMO = [
    ("1. Decision and evidence",
     "We should keep students by [two parts that work better together] because [the rule it follows] and [one problem from Discussion 1 that it solves]."),
    ("2. Biggest risk and trade-off",
     "Students could feel trapped if [risk]. We give up [what we lose] to gain [what we win]."),
    ("3. Next step and decision rule",
     "In the next three months we will [one action] and measure [one number]. We will change this decision if [result]."),
]
PLANQ = [
    "1. Two Tunghai services that work better together in one app, and what students get (Tool 1)",
    "2. One service students would use every week, and why (Tool 2)",
    "3. The teammate's quick fix: &ldquo;You can renew books and pay for lunch only in the Tunghai app, and students who do not use it pay double late fines.&rdquo; Value or trap? What will you do instead? (Tool 3)",
    "4. One fair rule for campus shops or clubs that join the app (Tool 3)",
]
P.append(part(9, "Exercise 3: Grow the library app into one app for campus life", "alone, 30 min with 2-minute presentations",
    look(REF["9"], "your answers in Parts 3 and 6")
    + do("Grow the library app (1K+ downloads) into one app students open every week, <b>without a trap</b>. <b>Step 1:</b> fill in your plan.")
    + table(["Question", "My plan"], [(q, [ta(f"p9_q{i}", "", 3)]) for i, q in enumerate(PLANQ)], widths=[34, 66])
    + do("<b>Step 2:</b> write a 3-bullet memo. Each grey sentence shows the shape: "
         "write your own sentence below it and replace every [bracket].")
    + '<div class="memo"><p class="to">To: The university leaders in charge of the Tunghai app</p>'
    + "".join(f'<p class="mh">{h}</p><p class="tpl">{escape(t)}</p>{ta(f"p9_m{i}", "", 3)}' for i, (h, t) in enumerate(MEMO))
    + "</div>"
    + do("<b>Step 3:</b> give a 2-minute presentation using your three bullets.")))

BODY = "\n".join(P)
NAV_ITEMS = [(1, "Warm-up"), (2, "Discussion 1"), (3, "Discussion 2"), (4, "My lock-in"), (5, "Your call"),
             (6, "Discussion 3"), (7, "Exercise 1"), (8, "Exercise 2"), (9, "Exercise 3")]
JUMP = "".join(f'<option value="part{no}">Part {no}: {lab}</option>' for no, lab in NAV_ITEMS) + '<option value="submit">Submit: Save as PDF</option>'
PART_BADGE = {no: bid for bid, _, _, parts in BADGES for no in parts}
NAV = ('<nav class="sidenav noprint" aria-label="Parts"><p class="navh">PARTS</p><ol>' + "".join(
    f'<li><a href="#part{no}" data-part="{no}"><span class="dot"></span><span class="nl"><b>Part {no}</b> {lab}</span>'
    + (f'<span class="nb" data-b="{PART_BADGE[no]}" title="Badge">&#9733;</span>' if no in PART_BADGE else "")
    + "</a></li>" for no, lab in NAV_ITEMS)
    + '<li><a href="#submit" class="navsubmit"><span class="nl"><b>Submit</b> Save as PDF</span></a></li>'
    + '</ol><p class="navk"><span class="dot"></span> not started <span class="dot half"></span> started '
      '<span class="dot full"></span> done</p></nav>')
BADGE_PANEL = ('<div class="badges"><h3>MY BADGES <span class="bcount" id="bcount">0 / ' + str(len(BADGES)) + '</span></h3>'
               '<div class="blist">' + "".join(
                   f'<div class="badge" data-b="{bid}"><span class="bico">&#9733;</span><span><b>{name}</b>'
                   f'<small>{cond}</small></span></div>' for bid, name, cond, _ in BADGES)
               + '</div><p class="bnote noprint">Badges are for careful work, not speed. They appear in your PDF.</p></div>')

HTML = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Lock-In Worksheet</title>
<style>
:root {{
  --ink:#1a1a1a; --muted:#555; --line:#b9b9b9; --accent:#1f4e9c;
  --input:#fffbe6; --inputline:#e6cf6e; --given:#f0f0f0; --bg:#ffffff;
}}
* {{ box-sizing:border-box; }}
html {{ background:var(--bg); color:var(--ink); }}
body {{ background:transparent; }}
body {{ margin:0; font:15px/1.5 "Segoe UI", Arial, "Noto Sans TC", sans-serif; }}
.wm {{ position:fixed; left:50%; top:50%; width:min(70vw,420px); transform:translate(-50%,-50%);
       z-index:-1; pointer-events:none; }}
.page {{ max-width:900px; margin:0 auto; padding:24px 16px 80px; }}
.sidenav {{ display:none; }}
.jump {{ font:inherit; font-size:14px; padding:6px 8px; border:1px solid #bbb; border-radius:5px; background:#fff; }}
.part {{ scroll-margin-top:70px; }}
@media (min-width:1180px) {{
  .sidenav {{ display:block; position:fixed; left:0; top:64px; bottom:0; width:230px; overflow-y:auto;
              padding:14px 12px 20px 16px; border-right:1px solid #e2e2e2; background:rgba(255,255,255,.92); z-index:4; }}
  .page, .toolbar .wrap {{ margin-left:max(250px, calc((100vw - 900px) / 2)); }}
  .jump, .toolbar {{ display:none; }}
}}
.navh {{ margin:0 0 8px; font-size:12px; letter-spacing:.08em; color:var(--muted); font-weight:700; }}
.sidenav ol {{ list-style:none; margin:0; padding:0; }}
.sidenav a {{ display:flex; align-items:center; gap:8px; padding:6px 8px; border-radius:5px; color:var(--ink);
              text-decoration:none; font-size:13.5px; line-height:1.3; }}
.sidenav a:hover {{ background:#eef3fb; }}
.sidenav a.active {{ background:#dfe6f2; }}
.sidenav a.active b {{ color:var(--accent); }}
.sidenav a.navsubmit {{ margin-top:6px; border-top:1px solid #e2e2e2; border-radius:0 0 5px 5px; padding-top:10px; color:#2e7d32; }}
#submit {{ scroll-margin-top:70px; }}
.nl {{ flex:1; }}
.nb {{ color:#ccc; font-size:15px; }}
.nb.on {{ color:#d4a106; }}
.dot {{ display:inline-block; width:11px; height:11px; border-radius:50%; border:2px solid #b5b5b5; flex:none; vertical-align:-1px; }}
.dot.half {{ border-color:#2e7d32; background:linear-gradient(90deg,#2e7d32 50%,transparent 50%); }}
.dot.full {{ border-color:#2e7d32; background:#2e7d32; }}
.navk {{ margin:14px 0 0; font-size:11.5px; color:var(--muted); line-height:1.8; }}
header h1 {{ font-size:26px; margin:0 0 2px; }}
header .sub {{ color:var(--muted); margin:0 0 16px; }}
.idgrid {{ display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:10px; margin-bottom:14px; }}
.idgrid label {{ font-size:13px; font-weight:600; display:block; }}
.idgrid input {{ width:100%; font:inherit; padding:7px 9px; border:1px solid var(--inputline);
                 background:var(--input); border-radius:4px; }}
.box {{ border:1.5px solid var(--accent); border-radius:6px; padding:10px 14px; margin:14px 0; }}
.box h3 {{ margin:0 0 6px; font-size:14px; letter-spacing:.04em; color:var(--accent); }}
.box ol {{ margin:0; padding-left:20px; }}
.toolbar {{ position:sticky; top:0; z-index:5; background:rgba(255,255,255,.96); border-bottom:1px solid #ddd;
            padding:8px 16px; display:flex; gap:10px; align-items:center; flex-wrap:wrap; }}
.saverow {{ display:flex; gap:14px; align-items:center; flex-wrap:wrap; margin-top:12px; padding-top:12px; border-top:1px solid #cfe3d0; }}
.btn.big {{ font-size:17px; padding:11px 22px; }}
.toolbar .wrap {{ max-width:900px; margin:0 auto; width:100%; display:flex; gap:10px; align-items:center; flex-wrap:wrap; }}
.btn {{ font:inherit; font-weight:600; border:0; border-radius:5px; padding:8px 14px; cursor:pointer; }}
.btn.primary {{ background:var(--accent); color:#fff; }}
.btn.ghost {{ background:#eee; color:#333; }}
.fname {{ font-size:14px; }}
.fname b {{ font-family:Consolas, Menlo, monospace; color:var(--accent); }}
.fname .eg {{ color:var(--muted); }}
.part {{ margin-top:30px; }}
.part h2 {{ font-size:19px; margin:0 0 6px; border-bottom:2px solid var(--accent); padding-bottom:4px; }}
.pno {{ color:var(--accent); }}
.min {{ font-size:13px; font-weight:400; color:var(--muted); }}
.look {{ margin:6px 0; font-size:14px; background:#eef3fb; padding:5px 9px; border-radius:4px; }}
.do {{ margin:4px 0; }}
.arrow {{ color:var(--accent); font-size:11px; margin-right:4px; }}
table.grid {{ width:100%; border-collapse:collapse; margin:10px 0; table-layout:fixed; }}
.grid th,.grid td {{ border:1px solid var(--line); padding:6px; vertical-align:top; font-size:14px; }}
.grid th {{ background:#dfe6f2; text-align:left; font-size:13px; }}
.grid tr.ex td {{ background:var(--given); color:#444; font-style:italic; }}
.grid td.lab {{ background:#fafafa; font-weight:600; font-size:13px; }}
textarea {{ width:100%; font:inherit; font-size:14px; border:1px solid var(--inputline); background:var(--input);
            border-radius:3px; padding:5px 6px; resize:vertical; overflow:hidden; min-height:2.2em; }}
textarea:focus,.idgrid input:focus {{ outline:2px solid var(--accent); outline-offset:0; }}
.pv {{ display:none; white-space:pre-wrap; }}
.opts {{ display:flex; flex-wrap:wrap; gap:4px 12px; }}
.opt {{ display:inline-flex; align-items:center; gap:4px; white-space:nowrap; font-size:14px; }}
.tpl {{ background:var(--given); color:#555; font-style:italic; padding:6px 9px; border-radius:4px; margin:6px 0; }}
.memo {{ border:1px solid var(--line); border-radius:6px; padding:10px 12px; margin:10px 0; }}
.memo .to {{ font-weight:600; margin:0 0 6px; }}
.memo .mh {{ font-weight:600; margin:12px 0 2px; }}
.submit {{ border-color:#2e7d32; }}
.submit h3 {{ color:#2e7d32; }}
.badges {{ border:1.5px solid #c9a227; border-radius:6px; padding:10px 14px; margin:14px 0; background:rgba(255,250,235,.9); }}
.badges h3 {{ margin:0 0 8px; font-size:14px; letter-spacing:.04em; color:#8a6d00; }}
.bcount {{ float:right; font-weight:700; }}
.blist {{ display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:8px; }}
.badge {{ display:flex; gap:8px; align-items:flex-start; padding:6px 8px; border-radius:5px; border:1px dashed #ccc;
          color:#888; background:#fafafa; }}
.badge > span > b {{ display:block; font-size:14px; }}
.badge small {{ display:block; font-size:12px; line-height:1.35; }}
.badge .bico {{ font-size:20px; line-height:1; color:#ccc; }}
.badge.on {{ border:1px solid #c9a227; background:#fff6d6; color:#3a3000; }}
.badge.on .bico {{ color:#d4a106; }}
.idstate {{ margin:-2px 0 10px; font-size:14px; color:#6b5600; background:#fff8e1; border-left:3px solid #c9a227;
            padding:6px 10px; border-radius:3px; }}
.idstate.ok {{ color:#1b5e20; background:#e8f5e9; border-left-color:#2e7d32; font-weight:700; }}
.idstate.glow, .sidenav a.glow {{ animation:glow .9s ease-out 2; border-radius:6px; }}
.bnote {{ margin:8px 0 0; font-size:12px; color:var(--muted); }}
.bhint {{ margin:4px 0; font-size:13px; color:#6b5600; background:#fff8e1; border-left:3px solid #c9a227;
          padding:4px 8px; border-radius:3px; }}
.bhint .bico {{ color:#c9a227; }}
.bhint .bstate {{ float:right; font-weight:700; color:#999; }}
.bhint.on .bstate {{ color:#2e7d32; }}
.toast {{ position:fixed; left:50%; bottom:24px; transform:translate(-50%,20px); opacity:0; transition:all .35s;
          background:#3a3000; color:#fff; padding:10px 18px; border-radius:22px; font-weight:600; z-index:20;
          box-shadow:0 4px 14px rgba(0,0,0,.25); pointer-events:none; }}
.toast.show {{ opacity:1; transform:translate(-50%,0); }}
@media (max-width:640px) {{
  .blist {{ grid-template-columns:1fr; }}
  .idgrid {{ grid-template-columns:1fr; }}
  table.grid, .grid thead, .grid tbody, .grid tr, .grid td {{ display:block; width:100%; }}
  .grid colgroup, .grid thead {{ display:none; }}
  .grid tr {{ border:1px solid var(--line); margin-bottom:8px; }}
  .grid td {{ border:0; border-top:1px solid #e3e3e3; }}
  .grid td[data-l]:not(.lab)::before {{ content:attr(data-l); display:block; font-size:12px; font-weight:600;
                                       color:var(--muted); font-style:normal; }}
  .grid td[data-l=""]::before {{ display:none; }}
}}
@page {{ size:A4; margin:15mm 14mm 16mm;
  @bottom-center {{ content:counter(page); font:10pt Arial, sans-serif; color:#444; }} }}
@media print {{
  * {{ -webkit-print-color-adjust:exact; print-color-adjust:exact; }}
  body {{ font-size:11pt; }}
  .toolbar,.noprint {{ display:none !important; }}
  .page {{ max-width:none; padding:0; }}
  .wm {{ width:130mm; }}
  textarea {{ display:none; }}
  .pv {{ display:block; min-height:1.6em; border:1px solid var(--inputline); background:var(--input);
         padding:3px 5px; border-radius:3px; font-size:10.5pt; }}
  .grid th,.grid td {{ font-size:10pt; padding:4px; }}
  .grid tr, .memo p, .look, .do {{ break-inside:avoid; }}
  .part h2 {{ break-after:avoid; font-size:14pt; }}
  .part.newpage {{ break-before:page; margin-top:0; }}
  .badges {{ break-inside:avoid; }}
  .badge:not(.on) {{ opacity:.6; }}
  .idgrid {{ grid-template-columns:repeat(2,1fr); }}
  ::placeholder {{ color:transparent; }}
  .keep {{ break-inside:avoid; }}
}}

/* badge celebration */
.celebrate {{ position:fixed; inset:0; z-index:50; pointer-events:none; display:flex; align-items:center; justify-content:center; }}
.celebrate canvas {{ position:absolute; inset:0; width:100%; height:100%; }}
.medal {{ position:relative; width:230px; text-align:center; }}
.medal .disc {{ position:relative; width:150px; height:150px; margin:0 auto; }}
.medal svg {{ width:150px; height:150px; display:block; }}
.medal .ring {{ transform-origin:75px 75px; animation:spin 1.6s cubic-bezier(.2,.7,.2,1) both; }}
.medal .star {{ transform-origin:75px 75px; animation:pop .7s cubic-bezier(.3,1.6,.5,1) .15s both; }}
.medal .lab {{ margin-top:10px; background:#3a3000; color:#fff; border-radius:20px; padding:8px 14px; font-weight:700;
              box-shadow:0 6px 18px rgba(0,0,0,.25); animation:rise .5s ease-out .35s both; }}
.medal .lab small {{ display:block; font-weight:400; font-size:12px; color:#f3e3a0; letter-spacing:.06em; }}
@keyframes spin {{ from {{ transform:rotate(-200deg) scale(.3); opacity:0; }} 60% {{ opacity:1; }} to {{ transform:rotate(0) scale(1); }} }}
@keyframes pop {{ from {{ transform:scale(0) rotate(-40deg); }} to {{ transform:scale(1) rotate(0); }} }}
@keyframes rise {{ from {{ transform:translateY(14px); opacity:0; }} to {{ transform:none; opacity:1; }} }}
@keyframes glow {{ 0% {{ box-shadow:0 0 0 0 rgba(212,161,6,.7); }} 100% {{ box-shadow:0 0 0 14px rgba(212,161,6,0); }} }}
.badge.glow, .nb.glow {{ animation:glow .9s ease-out 2; border-radius:6px; }}
@media (prefers-reduced-motion: reduce) {{ .medal .ring, .medal .star, .medal .lab {{ animation:none; }} }}
</style>
</head>
<body>
<img class="wm" src="assets/watermark_thu.png" alt="">
<div class="toolbar noprint"><div class="wrap">
  <select class="jump" id="jump" aria-label="Go to part"><option value="">Go to part ...</option>{JUMP}</select>
</div></div>
{NAV}
<div class="page">
<header>
  <h1>Worksheet</h1>
  <p class="sub">Session 5.2 &middot; The Ecosystem Lock-In Strategy &middot; Digital Transformation &amp; Platform Business Strategy</p>
  <div class="idgrid">
    <div><label for="sid">Student ID</label><input id="sid" data-k="sid" placeholder="s12345678" autocomplete="off"></div>
    <div><label for="fname">First name (in English)</label><input id="fname" data-k="fname" placeholder="Kevin" autocomplete="given-name"></div>
  </div>
  <p class="idstate noprint" id="idstate"></p>
</header>
{BADGE_PANEL}
<div class="box noprint">
  <h3>HOW TO USE THIS WORKSHEET</h3>
  <ol>
    <li>Write in the <b>yellow boxes</b>. Grey rows are examples: do not write there.</li>
    <li>Each part tells you what to <b>look at</b> in the lecture and what to <b>use</b> from earlier parts.</li>
    <li>Your answers stay in this browser while you work. Use the same computer and browser for the whole class.</li>
    <li>At the end of class, click <b>Save as PDF</b> and upload the PDF to <b>iLearn</b> (see the last box).</li>
  </ol>
</div>
{BODY}
<div class="box submit noprint" id="submit">
  <h3>SUBMIT AT THE END OF CLASS</h3>
  <ol>
    <li>Check that your <b>Student ID</b> and <b>first name</b> are filled in at the top.</li>
    <li>Click <b>Save as PDF</b> below. In the print window, choose <b>Destination: Save as PDF</b>, then <b>Save</b>.</li>
    <li>File name format: <b>StudentID_FirstName_{TAG}.pdf</b>, using <b>your own</b> student ID and first name
        (for example, a student with ID s12345678 named Kevin saves <i>s12345678_Kevin_{TAG}.pdf</i>).
        The name is usually filled in for you. If it is not, type your file name (shown below) yourself.</li>
    <li>Upload the PDF to <b>iLearn</b> by the end of class.</li>
  </ol>
  <div class="saverow">
    <button class="btn primary big" id="save">Save as PDF</button>
    <span class="fname">File name format: <b>StudentID_FirstName_{TAG}.pdf</b>
      <span class="eg">(for example, s12345678_Kevin_{TAG}.pdf)</span>
      <span id="yours" hidden><br>Your file name: <b id="pdfname"></b></span></span>
  </div>
</div>
</div>
<script>
(function () {{
  var P = "{STORE}:";
  var store = null;
  try {{ store = window.localStorage; store.getItem("x"); }} catch (e) {{ store = null; }}
  function get(k) {{ try {{ return store ? store.getItem(P + k) : null; }} catch (e) {{ return null; }} }}
  function set(k, v) {{ try {{ if (store) store.setItem(P + k, v); }} catch (e) {{}} }}
  if (!store) alert("This browser cannot keep your answers. Do not close or reload this page until you save the PDF.");

  function grow(t) {{ t.style.height = "auto"; t.style.height = (t.scrollHeight + 2) + "px"; }}
  function mirror(t) {{ var pv = t.nextElementSibling; if (pv && pv.classList.contains("pv")) pv.textContent = t.value; }}

  var fields = document.querySelectorAll("[data-k]");
  fields.forEach(function (el) {{
    var k = el.getAttribute("data-k"), v = get(el.type === "radio" ? k : k);
    if (el.type === "radio") {{ if (v !== null && el.value === v) el.checked = true; }}
    else if (v !== null) el.value = v;
    if (el.tagName === "TEXTAREA") {{ mirror(el); requestAnimationFrame(function () {{ grow(el); }}); }}
    var ev = el.type === "radio" ? "change" : "input";
    el.addEventListener(ev, function () {{
      set(k, el.value);
      if (el.tagName === "TEXTAREA") {{ grow(el); mirror(el); }}
    }});
  }});
  window.addEventListener("resize", function () {{ document.querySelectorAll("textarea").forEach(grow); }});

  // ----- good-habit badges -----
  function v(k) {{
    var els = document.querySelectorAll('[data-k="' + k + '"]');
    for (var i = 0; i < els.length; i++) {{
      var e = els[i];
      if (e.type === "radio") {{ if (e.checked) return e.value; }}
      else return (e.value || "").trim();
    }}
    return "";
  }}
  function rowFilled(prefix, row, cols) {{
    for (var c = 0; c < cols; c++) if (v(prefix + "_" + row + "_" + c)) return true;
    return false;
  }}
  function partner(prefix, cols) {{ return rowFilled(prefix, 2, cols) || rowFilled(prefix, 3, cols); }}
  function all(keys) {{ for (var i = 0; i < keys.length; i++) if (!v(keys[i])) return false; return true; }}
  var RULES = {{
    starter: function () {{ return all(["p1_day", "p1_annoy", "p1_svc", "p1_keep", "p1_lose"]); }},
    wheel: function () {{
      for (var i = 0; i < 3; i++) if (!v("p4_l" + i) || !v("p4_l" + i + "_vt")) return false;
      return true;
    }},
    fixer: function () {{
      for (var i = 0; i < 6; i++) {{
        var gb = v("p8_" + i + "_gb");
        if (!gb || !v("p8_" + i + "_r")) return false;
        if (gb === "Bad" && !v("p8_" + i + "_fix")) return false;
      }}
      var w = v("p8_warn"); return !!w && !/[\\[\\]]/.test(w);
    }},
    listener: function () {{ return partner("p2", 2) && partner("p3", 4) && partner("p6", 3); }},
    decider: function () {{ for (var i = 0; i < 4; i++) if (!v("p5_" + i) || !v("p5_" + i + "_why")) return false; return true; }},
    arrow: function () {{ for (var i = 0; i < 4; i++) if (!v("p7_" + i) || !v("p7_" + i + "_sw")) return false; return true; }},
    memo: function () {{
      for (var i = 0; i < 3; i++) {{ var t = v("p9_m" + i); if (!t || /[\\[\\]]/.test(t)) return false; }}
      return true;
    }}
  }};
  var NAMES = {{ starter: "Ice Breaker", listener: "Good Listener", wheel: "Lock-in Mapper", decider: "Decision Maker",
                 arrow: "Trap Spotter", fixer: "Plan Fixer", memo: "Memo Writer" }};
  var earned = {{}}, toastEl = document.createElement("div");
  toastEl.className = "toast noprint"; document.body.appendChild(toastEl);
  var toastTimer = null;
  function toast(msg) {{
    toastEl.textContent = msg; toastEl.classList.add("show");
    clearTimeout(toastTimer); toastTimer = setTimeout(function () {{ toastEl.classList.remove("show"); }}, 2600);
  }}

  // ----- badge celebration: spinning wheel medal, confetti, then it flies to its place -----
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var queue = [], busy = false;
  function medalSVG(kind) {{
    var teeth = "";
    for (var i = 0; i < 12; i++) {{
      teeth += '<rect x="70" y="4" width="10" height="16" rx="2" fill="#c9a227" transform="rotate(' + (i * 30) + ' 75 75)"/>';
    }}
    return '<svg viewBox="0 0 150 150" aria-hidden="true"><g class="ring">' + teeth +
      '<circle cx="75" cy="75" r="58" fill="#f6d55c" stroke="#c9a227" stroke-width="6"/>' +
      '<circle cx="75" cy="75" r="46" fill="none" stroke="#fff3c4" stroke-width="3" stroke-dasharray="6 6"/></g>' +
      '<g class="star">' + (kind === "ready"
        ? '<path d="M50 77 L68 95 L102 57" fill="none" stroke="#fff" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/>' +
          '<path d="M50 77 L68 95 L102 57" fill="none" stroke="#b8860b" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
        : '<path d="M75 40 L85 64 L111 66 L91 83 L97 109 L75 95 L53 109 L59 83 L39 66 L65 64 Z" ' +
          'fill="#fff" stroke="#b8860b" stroke-width="3" stroke-linejoin="round"/>') + '</g></svg>';
  }}
  function confetti(cv) {{
    var ctx = cv.getContext("2d"), W = cv.width = innerWidth, H = cv.height = innerHeight;
    var cols = ["#d4a106", "#f6d55c", "#1f4e9c", "#2e7d32", "#991b1b", "#7c3aed"], ps = [];
    for (var i = 0; i < 140; i++) {{
      var a = Math.random() * Math.PI * 2, sp = 4 + Math.random() * 9;
      ps.push({{ x: W / 2, y: H / 2 - 30, vx: Math.cos(a) * sp, vy: Math.sin(a) * sp - 4, r: 3 + Math.random() * 4,
                c: cols[i % cols.length], rot: Math.random() * 6, vr: (Math.random() - .5) * .4 }});
    }}
    var t0 = performance.now();
    (function frame(t) {{
      var k = (t - t0) / 1600; ctx.clearRect(0, 0, W, H);
      ps.forEach(function (p) {{
        p.vy += .25; p.vx *= .99; p.x += p.vx; p.y += p.vy; p.rot += p.vr;
        ctx.save(); ctx.globalAlpha = Math.max(0, 1 - k); ctx.translate(p.x, p.y); ctx.rotate(p.rot);
        ctx.fillStyle = p.c; ctx.fillRect(-p.r, -p.r / 2, p.r * 2, p.r); ctx.restore();
      }});
      if (k < 1) requestAnimationFrame(frame); else ctx.clearRect(0, 0, W, H);
    }})(t0);
  }}
  function title(b) {{
    if (b !== "ready") return NAMES[b];
    var fn = (document.getElementById("fname").value || "").trim();
    return "Ready, " + fn + "! Start Part 1";
  }}
  function target(b) {{
    if (b === "ready") {{
      var l = document.querySelector('.sidenav a[data-part="1"]');
      return (l && l.offsetParent !== null) ? l : document.getElementById("idstate");
    }}
    var nb = document.querySelector('.nb[data-b="' + b + '"]');
    if (nb && nb.offsetParent !== null) return nb;
    return document.querySelector('.badge[data-b="' + b + '"]');
  }}
  function celebrate(b) {{ queue.push(b); if (!busy) next(); }}
  function next() {{
    var b = queue.shift(); if (!b) {{ busy = false; return; }}
    busy = true;
    if (reduce || !document.body.animate) {{ toast("★ " + (b === "ready" ? "" : "Badge earned: ") + title(b)); setTimeout(next, 800); return; }}
    var ov = document.createElement("div"); ov.className = "celebrate noprint";
    var cv = document.createElement("canvas");
    var m = document.createElement("div"); m.className = "medal";
    m.innerHTML = '<div class="disc">' + medalSVG(b) + '</div><div class="lab"><small>' + (b === "ready" ? "STAGE 0 CLEAR" : "BADGE EARNED") + '</small>' + title(b) + '</div>';
    ov.appendChild(cv); ov.appendChild(m); document.body.appendChild(ov);
    confetti(cv);
    setTimeout(function () {{
      var tg = target(b), mr = m.getBoundingClientRect(), tr = tg.getBoundingClientRect();
      var dx = tr.left + tr.width / 2 - (mr.left + mr.width / 2), dy = tr.top + tr.height / 2 - (mr.top + mr.height / 2);
      var anim = m.animate([{{ transform: "none", opacity: 1 }},
                            {{ transform: "translate(" + dx + "px," + dy + "px) scale(.12)", opacity: .2 }}],
                           {{ duration: 650, easing: "cubic-bezier(.5,0,.75,0)", fill: "forwards" }});
      anim.onfinish = function () {{
        ov.remove();
        if (b === "ready") {{
          [document.getElementById("idstate"), document.querySelector('.sidenav a[data-part="1"]')].forEach(function (el) {{
            if (el) {{ el.classList.remove("glow"); void el.offsetWidth; el.classList.add("glow"); }}
          }});
        }}
        document.querySelectorAll('[data-b="' + b + '"]').forEach(function (el) {{
          if (el.classList.contains("badge") || el.classList.contains("nb")) {{
            el.classList.remove("glow"); void el.offsetWidth; el.classList.add("glow");
          }}
        }});
        setTimeout(next, 250);
      }};
    }}, 1700);
  }}
  function evalBadges(first) {{
    var n = 0;
    Object.keys(RULES).forEach(function (b) {{
      var on = RULES[b]();
      if (on) n++;
      document.querySelectorAll('[data-b="' + b + '"]').forEach(function (el) {{
        el.classList.toggle("on", on);
        var st = el.querySelector(".bstate"); if (st) st.textContent = on ? "Earned" : "Not yet";
      }});
      if (on && !earned[b] && !first) celebrate(b);
      earned[b] = on;
    }});
    document.getElementById("bcount").textContent = n + " / " + Object.keys(RULES).length;
  }}
  document.addEventListener("input", function () {{ evalBadges(false); }});
  document.addEventListener("change", function () {{ evalBadges(false); }});
  evalBadges(true);

  // ----- stage 0: student ID and first name -----
  var sidEl = document.getElementById("sid"), fnEl = document.getElementById("fname"), idEl = document.getElementById("idstate");
  var stage0Done = false;
  // only the length of the student ID is checked: 9 characters (for example, s12345678)
  function sidOk() {{ return (sidEl.value || "").trim().length === 9; }}
  function idReady() {{ return sidOk() && !!(fnEl.value || "").trim(); }}
  function idCheck(first, celebrateNow) {{
    var ok = idReady();
    idEl.classList.toggle("ok", ok);
    if (ok) idEl.textContent = "✔ Stage 0 clear: you are ready. Start Part 1.";
    else if ((sidEl.value || "").trim() && !sidOk()) idEl.textContent = "Stage 0: your Student ID should have 9 characters (for example, s12345678).";
    else idEl.textContent = "Stage 0: fill in your Student ID and first name (in English) to start.";
    if (first) {{ stage0Done = ok; return; }}
    if (!ok) {{ stage0Done = false; return; }}          // cleared again: the next completion celebrates again
    if (celebrateNow && !stage0Done) {{ stage0Done = true; celebrate("ready"); }}
  }}
  var idTimer = null;
  [sidEl, fnEl].forEach(function (el) {{
    // celebrate when the student stops typing for a moment, or leaves the box, or presses Enter
    el.addEventListener("input", function () {{
      idCheck(false, false);
      clearTimeout(idTimer); idTimer = setTimeout(function () {{ idCheck(false, true); }}, 900);
    }});
    el.addEventListener("change", function () {{ clearTimeout(idTimer); idCheck(false, true); }});
    el.addEventListener("keydown", function (e) {{ if (e.key === "Enter") el.blur(); }});
  }});
  idCheck(true, false);

  // ----- side navigation: progress per part and current part -----
  function partState(sec) {{
    var groups = {{}}, keys = [];
    sec.querySelectorAll("textarea[data-k], input[type=radio][data-k]").forEach(function (e) {{
      var k = e.getAttribute("data-k"); if (!(k in groups)) {{ groups[k] = false; keys.push(k); }}
      if (e.type === "radio" ? e.checked : (e.value || "").trim()) groups[k] = true;
    }});
    var done = keys.filter(function (k) {{ return groups[k]; }}).length;
    return done === 0 ? "" : (done === keys.length ? "full" : "half");
  }}
  var links = document.querySelectorAll(".sidenav a[data-part]");
  var nav = document.querySelector(".sidenav"), bar = document.querySelector(".toolbar");
  function placeNav() {{ nav.style.top = bar.offsetHeight + "px"; }}
  window.addEventListener("resize", placeNav); placeNav();
  document.getElementById("jump").addEventListener("change", function () {{
    var t = document.getElementById(this.value); if (t) t.scrollIntoView({{ behavior: "smooth" }}); this.value = "";
  }});
  function evalNav() {{
    links.forEach(function (a) {{
      var sec = document.getElementById("part" + a.getAttribute("data-part"));
      var st = partState(sec), d = a.querySelector(".dot");
      d.className = "dot" + (st ? " " + st : "");
    }});
  }}
  document.addEventListener("input", evalNav);
  document.addEventListener("change", evalNav);
  evalNav();
  if ("IntersectionObserver" in window) {{
    var io = new IntersectionObserver(function (ents) {{
      ents.forEach(function (en) {{
        if (!en.isIntersecting) return;
        var no = en.target.id.replace("part", "");
        links.forEach(function (a) {{ a.classList.toggle("active", a.getAttribute("data-part") === no); }});
      }});
    }}, {{ rootMargin: "-80px 0px -60% 0px" }});
    document.querySelectorAll("section.part").forEach(function (sec) {{ io.observe(sec); }});
  }}

  var baseTitle = document.title;
  function clean(s) {{ return (s || "").trim().replace(/[^A-Za-z0-9\\-]+/g, ""); }}
  function showName() {{
    var id = clean(document.getElementById("sid").value);
    var fn = clean(document.getElementById("fname").value);
    document.getElementById("yours").hidden = !(id && fn);
    document.getElementById("pdfname").textContent = id + "_" + fn + "_{TAG}.pdf";
  }}
  ["sid", "fname"].forEach(function (i) {{ document.getElementById(i).addEventListener("input", showName); }});
  showName();
  document.getElementById("save").addEventListener("click", function () {{
    var id = clean(document.getElementById("sid").value);
    var fn = clean(document.getElementById("fname").value);
    if (!id || !fn) {{
      alert("Please fill in your Student ID and first name (in English) at the top first.");
      (id ? document.getElementById("fname") : document.getElementById("sid")).focus();
      return;
    }}
    if (document.getElementById("sid").value.trim().length !== 9) {{
      alert("Your Student ID should have 9 characters (for example, s12345678). Please check it.");
      document.getElementById("sid").focus();
      return;
    }}
    document.querySelectorAll("textarea").forEach(mirror);
    document.title = id + "_" + fn + "_{TAG}";
    window.print();
  }});
  window.addEventListener("afterprint", function () {{ document.title = baseTitle; }});

}})();
</script>
</body>
</html>
"""

# start these parts on a new printed page, as in the Word worksheets
for no in (2, 3, 5, 6, 8, 9):
    HTML = HTML.replace(f'<section class="part " id="part{no}">', f'<section class="part newpage" id="part{no}">')

OUT.write_text(HTML, encoding="utf-8")
print("wrote", OUT.relative_to(ROOT))
