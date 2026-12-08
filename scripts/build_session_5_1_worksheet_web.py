"""Build the Session 5.1 worksheet as a web form.

Students fill it in on the web page, click "Save as PDF", and upload the PDF to iLearn.
Answers are kept in the browser (localStorage) while they work.
Output: worksheets/session_5_1_worksheet.html
"""
from html import escape
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "worksheets" / "session_5_1_worksheet.html"
TAG = "Flywheel"          # file name: StudentID_FirstName_Flywheel.pdf
STORE = "ws_5_1"          # localStorage key prefix
# slide numbers written by build_session_5_1_deck.py (build the deck first)
REF = json.loads((ROOT / "slides" / "session_5_1_refs.json").read_text(encoding="utf-8"))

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


def part(no, title, minutes, body, cls=""):
    return (f'<section class="part {cls}" id="part{no}"><h2><span class="pno">Part {no}</span> {title}'
            f' <span class="min">{minutes}</span></h2>{body}</section>')


P = []

# ---------- Part 1 ----------
P.append(part(1, "Warm-up: the app you open every day", "alone, 5 min",
    look(REF["1"])
    + do("Choose one app you open every day (for example Instagram, Dcard, Shopee, YouTube, Uber Eats).")
    + do("Write what became <b>better for you</b> because <b>many people</b> use it. You will use this again in Part 4.")
    + table(["", "My app", "What became better for me because many people use it"],
            [("My answer", [ta("p1_app", "App name", 1), ta("p1_better", "", 2)])],
            example=["", "Instagram", "Most of my friends and classmates are on it, so I can see their news and message them easily."],
            widths=[16, 26, 58])))

# ---------- Part 2 ----------
P.append(part(2, "Discussion 1: Why would you not use Tunghai Swap today?", "pair, 10 min",
    look(REF["2"])
    + do("Think as a <b>student buyer or seller</b>. Try two <b>different sides</b>.")
    + steps("problems")
    + table(["", "My problem as a student", "Why it happens because few people use Tunghai Swap"],
            disc_rows("p2", 2),
            example=["", "I cannot find my accounting textbook.", "Only 12 items, because few students sell there."],
            widths=[16, 42, 42])))

# ---------- Part 3 ----------
P.append(part(3, "Discussion 2: What would make you use it, and tell your friends?", "pair, 10 min",
    look(REF["3"], "your two problems from Part 2")
    + do("For each problem, write a fix. Then think one step further: if your fix brings more people, "
         "<b>what gets better for the next person?</b>")
    + steps("fixes")
    + table(["", "My problem (from Part 2)", "My fix", "Who comes more? (buyers or sellers)", "Then what gets better for everyone?"],
            disc_rows("p3", 4),
            example=["", "I cannot find my textbook.", "Seniors can post a book in one minute with a phone photo.",
                     "More sellers", "More books, so more buyers come and check every day."],
            widths=[13, 20, 24, 16, 27])))

# ---------- Part 4 ----------
P.append(part(4, "Draw your app's wheel", "alone, 3 min",
    look(REF["4"], "your app from Part 1")
    + do("Write your app's loop in three or four steps. The last step should lead back to step 1.")
    + do("Choose one arrow and finish the sentence with <b>because ...</b>")
    + table(["", "Step 1", "Step 2", "Step 3", "Step 4 (back to step 1)"],
            [("My app's loop", [ta(f"p4_s{i}", "", 2) for i in range(4)])],
            example=["", "More students post", "More useful posts", "More students read", "More students post"],
            widths=[16, 21, 21, 21, 21])
    + table(["", "One arrow: more ... leads to more ...", "because ..."],
            [("My arrow", [ta("p4_arrow", "", 2), ta("p4_because", "", 2)])],
            example=["", "More useful posts lead to more readers", "students find answers there that they cannot find anywhere else"],
            widths=[16, 42, 42])))

# ---------- Part 5 ----------
CALLS = [
    ("Rule 1", "ofo, 2017", "A: put millions more bikes on the streets quickly. B: grow slowly and check each bike first."),
    ("Rule 2", "Amazon, 2005", "A: spend more on advertising. B: a yearly membership with free two-day shipping."),
    ("Rule 3", "Costco hot dog", "A: raise the $1.50 price. B: keep $1.50 and keep prices low."),
    ("Rule 4", "Amazon, 2022", "A: cut back the shops to stop the loss. B: keep investing, paid by AWS profit."),
]
P.append(part(5, "Your call: four real choices", "alone, during the four rules",
    look(REF["5"])
    + do("Before the answer is shown, choose <b>A</b> or <b>B</b>, raise your hand, and write one reason.")
    + do("Any choice is fine. A good reason uses the rule.")
    + table(["Rule", "Company", "The choice", "My choice", "My reason"],
            [(f"<b>{r}</b>", [c, escape(t), radios(f"p5_{i}", ["A", "B"]), ta(f"p5_{i}_why", "", 2)])
             for i, (r, c, t) in enumerate(CALLS)],
            widths=[9, 13, 33, 12, 33])))

# ---------- Part 6 ----------
P.append(part(6, "Discussion 3: Tunghai Swap, good and bad points", "pair, 10 min",
    look(REF["6"],
         "Parts 2 and 3. You will use this in Part 9.")
    + do("What could make the Tunghai Swap wheel turn <b>faster</b> (good point)? "
         "What could <b>stop it</b> or turn it backward (bad point)?")
    + do("<b>Alone (3 min):</b> write one good point and one bad point of your own in the <b>My</b> rows.")
    + do("<b>Pair (5 min):</b> explain yours and listen to your partner's. "
         "Write your partner's <b>different</b> points in the <b>From my partner</b> rows.")
    + do("<b>Class (2 min):</b> some students present from their own worksheet.")
    + table(["", "Good or bad point", "A similar company", "The rule that helps or protects"],
            disc_rows("p6", 3, labels=("My good point", "My bad point", "From my partner 1", "From my partner 2")),
            example=["", "Bad point: a seller sells a broken lamp, and students stop trusting the site.",
                     "oBike: the wheel turned backward.",
                     "Rule 1: &ldquo;more sellers bring more buyers&rdquo; is true only if the items are good, so buyers rate every seller."],
            widths=[15, 33, 22, 30])))

# ---------- Part 7 ----------
ARROWS = [
    "(a) A food delivery app: more restaurants lead to more customers",
    "(b) A small bakery: more customers lead to lower flour prices (it buys 20 kg a week)",
    "(c) A language app: more learners lead to better lessons",
    "(d) A clothing shop: more ads lead to more loyal customers",
]
P.append(part(7, "Exercise 1: Is the arrow strong or weak?", "alone, 10 min",
    look(REF["7"])
    + do("Finish each sentence with <b>because ...</b> Then choose <b>Strong</b> or <b>Weak</b>. "
         "If you cannot finish the sentence, the arrow is weak.")
    + table(["Arrow", "because ...", "Strong or weak?"],
            [(escape(a), [ta(f"p7_{i}", "", 2), radios(f"p7_{i}_sw", ["Strong", "Weak"])]) for i, a in enumerate(ARROWS)],
            example=["A video site: more viewers lead to more video makers",
                     "video makers go where they can earn money from many viewers", "Strong"],
            widths=[38, 42, 20])))

# ---------- Part 8 ----------
PLAN = [
    "1. Spend all $20,000 on Instagram ads to bring more readers.",
    "2. Give every reader 50% off all notes for one month.",
    "3. Give note writers 70% of each sale and a free tool that turns phone photos into clean notes.",
    "4. When NoteHub grows and its cost for each sale falls, lower the price of notes for readers.",
    "5. Let anyone upload any notes, with no check.",
    "6. Use only the investors' money, with no plan for when it runs out.",
]
P.append(part(8, "Exercise 2: Fix NoteHub's flywheel plan", "alone, 20 min",
    look(REF["8"], "Tools 1 to 3")
    + do("<b>Step 1:</b> for each plan point, choose good or bad and the rule. Write a fix <b>only if it is bad</b>.")
    + table(["Plan point", "Good or bad?", "Which rule? (Rule 1 to 4)", "My fix (only if bad)"],
            [(escape(p), [radios(f"p8_{i}_gb", ["Good", "Bad"]), radios(f"p8_{i}_r", ["1", "2", "3", "4"]), ta(f"p8_{i}_fix", "", 2)])
             for i, p in enumerate(PLAN)],
            example=["A ride app: give drivers free cars, although riders say there are already too many drivers",
                     "Bad", "2", "Spend the money on bringing riders, the step that is missing."],
            widths=[34, 12, 18, 36])
    + '<div class="keep">' + do("<b>Step 2: warn the CEO.</b> Write the sentence in grey, replace every [bracket] with your own words.")
    + '<p class="tpl">The most dangerous point is [number], because [what could happen to readers or writers]. '
      'It breaks [rule], so we should [your fix].</p>'
    + ta("p8_warn", "The most dangerous point is ...", 4) + "</div>"))

# ---------- Part 9 ----------
MEMO = [
    ("1. Decision and evidence",
     "We should push [push point] by [action] because [the rule it follows] and [one problem from Discussion 1 that it solves]."),
    ("2. Biggest risk and trade-off",
     "The wheel could stop if [risk]. We give up [what we lose] to gain [what we win]."),
    ("3. Next step and decision rule",
     "In the next three months we will [one action] and measure [one number]. We will change this decision if [result]."),
]
PLANQ = [
    "1. Draw the loop: four steps (Tool 1)",
    "2. Your weakest arrow, and why (Tool 1)",
    "3. Your push point, and what you will do there (Tool 2)",
    "4. What could stop the wheel, and how you protect it (Tool 3)",
]
P.append(part(9, "Exercise 3: Start the Tunghai Swap wheel", "alone, 30 min with 2-minute presentations",
    look(REF["9"], "your answers in Parts 3 and 6")
    + do("<b>Step 1:</b> fill in your plan.")
    + table(["Question", "My plan"], [(q, [ta(f"p9_q{i}", "", 3)]) for i, q in enumerate(PLANQ)], widths=[34, 66])
    + do("<b>Step 2:</b> write a 3-bullet memo. Each grey sentence shows the shape: "
         "write your own sentence below it and replace every [bracket].")
    + '<div class="memo"><p class="to">To: The President, Tunghai Student Association</p>'
    + "".join(f'<p class="mh">{h}</p><p class="tpl">{escape(t)}</p>{ta(f"p9_m{i}", "", 3)}' for i, (h, t) in enumerate(MEMO))
    + "</div>"
    + do("<b>Step 3:</b> give a 2-minute presentation using your three bullets.")))

BODY = "\n".join(P)

HTML = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Flywheel Worksheet</title>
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
.toolbar .wrap {{ max-width:900px; margin:0 auto; width:100%; display:flex; gap:10px; align-items:center; flex-wrap:wrap; }}
.btn {{ font:inherit; font-weight:600; border:0; border-radius:5px; padding:8px 14px; cursor:pointer; }}
.btn.primary {{ background:var(--accent); color:#fff; }}
.btn.ghost {{ background:#eee; color:#333; }}
.status {{ color:var(--muted); font-size:13px; margin-left:auto; }}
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
@media (max-width:640px) {{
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
  .idgrid {{ grid-template-columns:repeat(2,1fr); }}
  ::placeholder {{ color:transparent; }}
  .keep {{ break-inside:avoid; }}
}}
</style>
</head>
<body>
<img class="wm" src="assets/watermark_thu.png" alt="">
<div class="toolbar noprint"><div class="wrap">
  <button class="btn primary" id="save">Save as PDF</button>
  <span class="fname">File name format: <b>StudentID_FirstName_{TAG}.pdf</b>
    <span class="eg">(for example, s1234567_Kevin_{TAG}.pdf)</span>
    <span id="yours" hidden><br>Your file name: <b id="pdfname"></b></span></span>
  <span class="status" id="status">Your answers are saved in this browser as you type.</span>
</div></div>
<div class="page">
<header>
  <h1>Worksheet</h1>
  <p class="sub">Session 5.1 &middot; The Flywheel Strategy &middot; Digital Transformation &amp; Platform Business Strategy</p>
  <div class="idgrid">
    <div><label for="sid">Student ID</label><input id="sid" data-k="sid" placeholder="s1234567" autocomplete="off"></div>
    <div><label for="fname">First name (in English)</label><input id="fname" data-k="fname" placeholder="Kevin" autocomplete="given-name"></div>
  </div>
</header>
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
<div class="box submit noprint">
  <h3>SUBMIT AT THE END OF CLASS</h3>
  <ol>
    <li>Check that your <b>Student ID</b> and <b>first name</b> are filled in at the top.</li>
    <li>Click <b>Save as PDF</b>. In the print window, choose <b>Destination: Save as PDF</b>, then <b>Save</b>.</li>
    <li>File name format: <b>StudentID_FirstName_{TAG}.pdf</b>, using <b>your own</b> student ID and first name
        (for example, a student with ID s1234567 named Kevin saves <i>s1234567_Kevin_{TAG}.pdf</i>).
        The name is usually filled in for you, and your own file name is shown next to the Save as PDF button. If it is not filled in, type it yourself.</li>
    <li>Upload the PDF to <b>iLearn</b> by the end of class.</li>
  </ol>
</div>
</div>
<script>
(function () {{
  var P = "{STORE}:";
  var store = null;
  try {{ store = window.localStorage; store.getItem("x"); }} catch (e) {{ store = null; }}
  function get(k) {{ try {{ return store ? store.getItem(P + k) : null; }} catch (e) {{ return null; }} }}
  function set(k, v) {{ try {{ if (store) store.setItem(P + k, v); }} catch (e) {{}} }}
  var status = document.getElementById("status");
  if (!store) status.textContent = "This browser cannot keep your answers. Do not close or reload the page.";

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
      if (store) status.textContent = "Saved in this browser.";
    }});
  }});
  window.addEventListener("resize", function () {{ document.querySelectorAll("textarea").forEach(grow); }});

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
    if (!/^s\\d{{7}}$/i.test(id) && !confirm("Your Student ID usually looks like s1234567. Save anyway?")) return;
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
