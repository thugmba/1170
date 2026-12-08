"""Build the Session 5.1 lecture deck (HTML + PDF) for course 1170.

Usage: python3 scripts/build_session_5_1_deck.py   (run before build_session_5_1_worksheet_web.py)
Session 5.1 is the interactive version of Session 4.1 (Flywheel). Same style as the Session 3.4 deck.
Order follows 1170.md: warm-up -> problem -> Discussions 1-2 -> concept -> big companies -> rules (Your call)
-> good and bad points -> Discussion 3 -> tools -> exercises. Answer keys go to the end.
Writes slides/session_5_1_refs.json: the slides each worksheet part should look at.
"""
from pathlib import Path
import json
import math
import re
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_session_2_1_deck import card, ul, tmpl  # noqa: E402
from build_session_2_2_deck import two, flexcard, tbox, term, build  # noqa: E402

SESSION = "5.1"
TITLE = "The Flywheel Strategy"
slides = []


def slide(eyebrow, title, body, footer):
    slides.append((re.sub(r"^\d+\. ", "", eyebrow), title, body, footer))


def logo(name, h=1.1):
    return (f'<img src="../assets/images/logo_{name}.png" alt="{name} logo" '
            f'style="height:{h}in;width:{h}in;object-fit:contain;flex:none;">')


def task(text):
    return f'<p style="font-size:30px;line-height:1.3;margin:0 0 .18in;color:#172033;"><b>Your task:</b> {text}</p>'


def table(header, rows, widths, fs=26):
    cols = "".join(f'<col style="width:{w}%">' for w in widths)
    head = "<tr>" + "".join(f"<th>{h}</th>" for h in header) + "</tr>"
    body = "".join("<tr>" + "".join(f'<td style="font-size:{fs}px;padding:.07in .1in;">{c}</td>' for c in r) + "</tr>"
                   for r in rows)
    return f'<table style="table-layout:fixed;"><colgroup>{cols}</colgroup>{head}{body}</table>'


def discussion(no, part, title, why, mine, header, example, widths, where="<b>My idea</b> rows"):
    slide(f"DISCUSSION {no} / PAIRS / 10 MIN / WORKSHEET PART {part}", title,
          two(flexcard("Why we discuss this", f"<p>{why}</p>", "card", "PURPOSE"),
              flexcard("Steps", ul([f"<b>Alone, 3 min:</b> write {mine} in the {where}.",
                                    "<b>Pair, 5 min:</b> share. Add your partner's different ideas in <b>From my partner</b>.",
                                    "<b>Class, 2 min:</b> some students present."]),
                       "card", "HOW"))
          + '<div class="small-label" style="margin-top:.22in;">WHAT YOU WRITE (EXAMPLE ROW)</div>'
          + table(header, [example], widths, fs=24 if len(header) > 3 else 27),
          f"SESSION {SESSION} / DISCUSSION {no}")


def loop(nodes, w=760, h=560, color="#991b1b", box="#ffffff", fs=24, bw=250, stopped=False):
    """Flywheel diagram: nodes around a circle, arrows clockwise. nodes: list of strings ('\\n' = new line)."""
    cx, cy, rx, ry = w / 2, h / 2, w / 2 - bw / 2 - 6, h / 2 - 52
    n = len(nodes)
    ang = [(-90 + 360 * i / n) for i in range(n)]
    pts = [(cx + rx * math.cos(math.radians(a)), cy + ry * math.sin(math.radians(a))) for a in ang]
    dash = ' stroke-dasharray="10 8"' if stopped else ""
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
           f'<defs><marker id="ah{id(nodes)}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
           f'<path d="M0,0 L10,5 L0,10 z" fill="{color}"/></marker></defs>']
    for i in range(n):
        a0, a1 = ang[i], ang[(i + 1) % n] + (360 if i == n - 1 else 0)
        gap = 360 / n * 0.28
        s, e = math.radians(a0 + gap), math.radians(a1 - gap)
        x0, y0 = cx + rx * math.cos(s), cy + ry * math.sin(s)
        x1, y1 = cx + rx * math.cos(e), cy + ry * math.sin(e)
        out.append(f'<path d="M{x0:.1f},{y0:.1f} A{rx:.1f},{ry:.1f} 0 0 1 {x1:.1f},{y1:.1f}" fill="none" '
                   f'stroke="{color}" stroke-width="4"{dash} marker-end="url(#ah{id(nodes)})"/>')
    for (x, y), t in zip(pts, nodes):
        lines = t.split("\n")
        bh = 22 + len(lines) * (fs + 6)
        out.append(f'<rect x="{x - bw / 2:.1f}" y="{y - bh / 2:.1f}" width="{bw}" height="{bh}" rx="10" '
                   f'fill="{box}" stroke="#172033" stroke-width="2"/>')
        y0 = y - (len(lines) - 1) * (fs + 6) / 2 + fs * 0.35
        for k, ln in enumerate(lines):
            out.append(f'<text x="{x:.1f}" y="{y0 + k * (fs + 6):.1f}" text-anchor="middle" '
                       f'font-family="Arial, sans-serif" font-size="{fs}" fill="#172033">{ln}</text>')
    out.append("</svg>")
    return "".join(out)


# ---------- Cover and how we work ----------
slide(f"MODULE 5 / INTERACTIVE SESSIONS / SESSION {SESSION}", "",
      f'<div style="margin-top:1.1in;"><p style="margin:0;font:700 96px/1.05 \'Times New Roman\';color:#172033;">{TITLE}</p>'
      '<p style="margin:.35in 0 0;font:400 46px/1.3 \'Times New Roman\';color:#354052;">'
      "Why do some apps get better every time more people join?</p></div>",
      "COURSE 1170 / DIGITAL TRANSFORMATION &amp; PLATFORM STRATEGY")

slide("HOW WE WORK TODAY", "Discuss in pairs, write on the web worksheet",
      ul(["<b>Open:</b> on the course page (Session 5.1), click <b>Open the Worksheet</b>. It opens as a web page.",
          "<b>Write:</b> type in the <b>yellow boxes</b>. Your answers stay in this browser while you work.",
          "<b>Discussions:</b> talk with the classmate next to you (pairs). First write your own ideas, then add your partner's different ideas.",
          "<b>Presenting:</b> the teacher asks some students to present from their own worksheet, so finish every part."]).replace(
          "<ul>", '<ul style="font-size:36px;line-height:1.5;">'),
      f"SESSION {SESSION} / CLASS RULES")

# ---------- Warm-up and the problem ----------
slide("WARM-UP / ALONE / 5 MIN / WORKSHEET PART 1", "The app you open every day",
      '<div style="display:flex;gap:.5in;margin:.05in 0 .3in;">'
      + logo("dcard", 1.3) + logo("youtube", 1.3) + logo("ubereats", 1.3) + logo("amazon", 1.3) + "</div>"
      + '<p class="statement">Choose one app you open every day. What became <u>better for you</u> because <u>many people</u> use it?</p>'
      + card("Example", '<p style="font-size:30px">Instagram: most of my friends and classmates are on it, '
             "so I can see their news and message them easily.</p>", "card", "WHAT YOU WRITE")
      + '<div class="takeaway">Keep your answer: you will use it again in Part 4.</div>',
      f"SESSION {SESSION} / WARM-UP")

slide("WARM-UP / ALONE / 3 MIN / WORKSHEET PART 1", "The last used item you bought",
      '<p class="statement">Think of the last used (second-hand) item you bought online. '
      "Write the app, what you bought, one <u>good point</u>, and one <u>bad point</u> of buying there.</p>"
      + table(["APP", "WHAT I BOUGHT", "GOOD POINT", "BAD POINT"],
              [["<i>Carousell</i>", "<i>A used desk lamp</i>",
                "<i>Cheaper than a new one, and the seller lived near campus.</i>",
                "<i>The seller replied late, and the lamp had a scratch that the photo did not show.</i>"]],
              [16, 18, 30, 36], fs=27)
      + '<p style="font-size:28px;margin-top:.2in;">Never bought a used item? Write about the <b>last new item</b> you bought online.</p>'
      + '<div class="takeaway">Keep your good and bad points: you will use them in Discussion 1.</div>',
      f"SESSION {SESSION} / WARM-UP 2")


def side(who, qs):
    return (f'<div class="card" style="padding:.14in .2in;flex:1;"><h3 style="font-size:30px;margin:0 0 .06in;">{who}</h3>'
            f'<p style="font-size:25px;line-height:1.3;">{qs}</p></div>')


slide("THE PROBLEM", "Then what happens when almost nobody uses an app?",
      '<div style="display:flex;gap:.35in;align-items:center;">'
      '<div style="flex:1;">'
      + card("Tunghai Swap", '<p style="font-size:28px">A new website where Tunghai students buy and sell used textbooks, '
             "desk lamps, and bikes. After one month: <b>only 12 items</b> and very few visitors.</p>", "card", "IMAGINE")
      + "</div><div>" + loop(["Few sellers", "Few items", "Few buyers come", "Sellers give up"],
                             w=640, h=270, fs=22, bw=200, stopped=True) + "</div></div>"
      '<div style="display:flex;gap:.16in;margin-top:.15in;">'
      + side("Finding", "Can you find the book you need?")
      + side("Price", "Is it cheaper than a new one?")
      + side("Trust", "Do you trust the seller and the item?")
      + side("Time", "Can you sell or buy quickly, near campus?")
      + "</div>"
      '<div class="takeaway">The wheel does not turn. As a student buyer or seller, why would you not use it?</div>',
      f"SESSION {SESSION} / THE PROBLEM")

discussion(1, 2, "Discussion 1: Why would you not use Tunghai Swap today?",
           "Find the problems you would have <b>as a student buyer or seller</b>: finding, price, trust, and time. "
           "Start from your bad points in the warm-up. You will solve these problems in Discussion 2.",
           "your own two problems",
           ["MY PROBLEM AS A STUDENT", "WHY IT HAPPENS BECAUSE FEW PEOPLE USE TUNGHAI SWAP"],
           ["<i>I cannot find my accounting textbook.</i>", "<i>Only 12 items, because few students sell there.</i>"],
           [45, 55])

discussion(2, 3, "Discussion 2: What would make you use it, and tell your friends?",
           "Find a fix for each problem from Discussion 1. Then think one step further: if your fix brings more people, "
           "<b>what gets better for the next person?</b>",
           "a fix for each of your two problems",
           ["MY PROBLEM (DISCUSSION 1)", "MY FIX", "WHO COMES MORE?", "THEN WHAT GETS BETTER?"],
           ["<i>I cannot find my textbook.</i>", "<i>Seniors can post a book in one minute with a phone photo.</i>",
            "<i>More sellers</i>", "<i>More books, so more buyers come and check every day.</i>"], [22, 30, 16, 32])

# ---------- Concept ----------
slide("YOU JUST DREW A FLYWHEEL", "Your Discussion 2 table is a loop",
      '<div style="display:flex;gap:.4in;align-items:center;">'
      '<div style="flex:1;">'
      + table(["IN YOUR TABLE", "THE STRATEGY WORD"],
              [["My fix", "<b>Push</b>"],
               ["Who comes more? Then what gets better?", "<b>Arrows</b>"],
               ["The last arrow brings even more people", "<b>The loop is closed: the wheel turns</b>"]], [55, 45], fs=28)
      + "</div><div>" + loop(["More books", "More buyers\ncome", "Sellers sell\nquickly", "More sellers\npost"],
                             w=600, h=470, fs=25, bw=200) + "</div></div>",
      f"SESSION {SESSION} / FROM YOUR IDEAS TO THE STRATEGY")

slide("THE STRATEGY IN ONE PARAGRAPH", f"What is the {TITLE[4:]}?",
      '<p class="para">The business is a <b>loop</b> in which each part pushes the next. A <b>flywheel</b> is a heavy wheel: '
      "it is hard to start, but once it turns, each push makes it spin faster. Instead of paying again and again for growth "
      "(for example, with ads), the company invests in the parts of the loop that keep turning on their own.</p>"
      '<div class="takeaway">Use it when growth in one part really makes another part better, and when you have enough money '
      "to keep pushing until the wheel turns by itself.</div>",
      f"SESSION {SESSION} / STRATEGY OVERVIEW")

slide("WORDS YOU NEED FIRST", "Flywheel, arrow, push point",
      term("Flywheel (loop)", "Business steps in a circle, in which each step makes the next one stronger.",
           "more books, more buyers, more sellers, more books.")
      + term("Arrow", "One link in the loop: \"more of this leads to more of that, because ...\"",
             "more buyers lead to more sellers, because sellers go where they can sell quickly.")
      + term("Push point", "The one step where money or effort turns the whole wheel.",
             "make posting a book very easy, so more books arrive."),
      f"SESSION {SESSION} / KEY TERMS 1 OF 2")

slide("WORDS YOU NEED FIRST", "Marketplace, economies of scale, retention",
      term("Marketplace", "An online store where outside sellers sell their own products.",
           "students sell their own used books on Tunghai Swap.")
      + term("Economies of scale", "Lower cost for each sale when a business grows.",
             "one delivery trip with 20 orders costs less per order than a trip with one order.")
      + term("Retention", "Customers who keep coming back after their first use.",
             "a student who bought one book checks Tunghai Swap again next term."),
      f"SESSION {SESSION} / KEY TERMS 2 OF 2")

# ---------- Big companies ----------
WHEELS = [("amazon", "Amazon", "Lower prices, more choice &rarr; more buyers &rarr; more outside sellers &rarr; more choice",
           "Almost anything, cheap and fast"),
          ("costco", "Costco", "Low prices &rarr; more members &rarr; more buying power &rarr; even lower prices",
           "Prices stay low, so members renew"),
          ("ubereats", "Uber Eats", "More restaurants &rarr; more customers &rarr; more orders per driver &rarr; faster delivery",
           "More choice, faster food"),
          ("youtube", "YouTube", "More viewers &rarr; creators earn more &rarr; more videos &rarr; more viewers",
           "A new video on any topic, every day"),
          ("dcard", "Dcard", "More students post &rarr; more useful posts &rarr; more readers &rarr; more posts",
           "Reviews of courses, jobs, restaurants")]
slide("BIG COMPANIES' WHEELS", "Every big flywheel gives users a reason to come back",
      '<table style="table-layout:fixed;"><colgroup><col style="width:9%"><col style="width:15%"><col style="width:48%"><col style="width:28%"></colgroup>'
      "<tr><th></th><th>COMPANY</th><th>THE LOOP</th><th>WHAT STUDENTS FEEL</th></tr>"
      + "".join(f'<tr><td style="padding:.03in;">{logo(k, .7)}</td><td style="font-size:26px;"><b>{n}</b></td>'
                f'<td style="font-size:25px;">{d}</td><td style="font-size:25px;">{c}</td></tr>' for k, n, d, c in WHEELS)
      + "</table>",
      f"SESSION {SESSION} / REAL COMPANIES")

slide("BIG COMPANIES' WHEELS / AMAZON", "Amazon's flywheel: Jeff Bezos's sketch (2001)",
      '<div style="display:flex;gap:.4in;align-items:center;">'
      + loop(["Lower prices", "More\ncustomers", "More outside\nsellers", "More choice", "Growth lowers\ncosts"],
             w=720, h=560, fs=25, bw=220)
      + '<div style="flex:1;">' + card("Read the loop", ul([
          "Each box makes the next one bigger.",
          "Outside sellers add choice without Amazon buying the products first.",
          "Savings from growth go back into lower prices."]), "card", "HOW IT TURNS") + "</div></div>",
      f"SESSION {SESSION} / AMAZON'S LOOP")

slide("ACTIVITY / ALONE / 3 MIN / WORKSHEET PART 4", "Draw your app's wheel",
      '<p class="statement">Go back to your app from the warm-up (Part 1).</p>'
      + ul(["Write its loop in <b>three or four steps</b>. The last step leads back to step 1.",
            "Choose one arrow and finish the sentence: \"more ... leads to more ..., <b>because</b> ...\""]).replace(
          "<ul>", '<ul style="font-size:34px;line-height:1.5;">')
      + '<div style="display:flex;gap:.4in;align-items:center;margin-top:.1in;">'
      + loop(["More students\npost", "More useful\nposts", "More students\nread"], w=560, h=330, fs=22, bw=190)
      + '<div class="takeaway" style="flex:1;margin:0;">Example (Dcard): more useful posts lead to more readers, '
      "because students find answers there that they cannot find anywhere else.</div></div>",
      f"SESSION {SESSION} / ACTIVITY")

# ---------- Rules with Your call ----------
RULES = [
    ("Rule 1", "Check every arrow of your loop", "ofo", "ofo, 2017",
     "ofo believed: \"more bikes bring more riders, and more riders lower our cost per ride.\"",
     "Put millions more bikes on city streets quickly.", "Grow more slowly; first check that each bike is used often and repaired.",
     "ofo chose <b>A</b>. More bikes did not lower its costs: many were broken, lost, or rarely used. "
     "In December 2018, more than <b>10 million</b> users asked for their deposits back, and ofo could not pay them all.",
     "For each arrow, ask: does more of this really lead to more of that? If you cannot finish \"because ...\", the wheel will not turn.",
     "Check \"more buyers lead to more sellers\": ask ten seniors if they would sell more.",
     "Drawing a nice circle without checking the arrows."),
    ("Rule 2", "Push the step that turns the whole wheel", "amazon", "Amazon, 2005",
     "Amazon wants customers to buy more often.",
     "Spend more money on advertising.", "A yearly membership with free two-day shipping, although shipping costs a lot.",
     "Amazon chose <b>B</b>: Amazon Prime, February 2005, <b>$79 a year</b>. Members shop more often, more buyers bring more "
     "outside sellers, and by 2023 outside sellers sold about <b>60%</b> of the items on Amazon.",
     "Usually the push point is what customers feel: lower prices, more choice, or faster delivery. It helps every other step.",
     "Push the number of books (make posting easy), not ads: buyers who find nothing do not come back.",
     "Spending on ads when the product is still empty. New users come, find nothing, and leave."),
    ("Rule 3", "Give the savings back to customers", "costco", "Costco hot dog",
     "Since 1985, Costco has sold a hot dog and a drink for $1.50. Costs have gone up many times.",
     "Raise the price: everyone else has.", "Keep $1.50, and keep prices low for members.",
     "Costco chose <b>B</b>. The combo is still <b>$1.50</b>; with inflation it would cost about $4.50. "
     "Prices stay low in the whole store, and about <b>90%</b> of members worldwide renew each year.",
     "When the wheel spins faster and costs fall, use the savings to lower prices or improve service.",
     "As it grows, keep posting free for students instead of starting a fee.",
     "Keeping all the savings as profit. Customers see no change, and the wheel slows down."),
    ("Rule 4", "Pay for the wheel with steady money", "amazon", "Amazon, 2022",
     "Amazon's online shops lost about $10.6 billion in 2022.",
     "Cut back: raise prices and slow down delivery to stop the loss.",
     "Keep investing in the shops, paid for by profit from AWS, its cloud business.",
     "Amazon chose <b>B</b>. AWS earned about <b>$22.8 billion</b> of operating profit in 2022 and kept the company "
     "profitable, so the shopping wheel kept turning.",
     "A flywheel is slow at first. Fund it with a part of the business that already makes a profit, and know how long you can wait.",
     "Start small and cheap, for example with student volunteers, so the site can wait a year.",
     "Buying growth with discounts paid by investors (see Jet.com in the bad points)."),
]


def choice(letter, text):
    return (f'<div class="card" style="flex:1;"><div style="font:700 60px \'Times New Roman\';color:#991b1b;">{letter}</div>'
            f'<p style="font-size:34px;">{text}</p></div>')


for no, name, lg, comp, q, a, b, happened, rule, swap, mistake in RULES:
    slide(f"{no.upper()} / YOUR CALL / WORKSHEET PART 5", f"Your call: {comp}",
          '<div style="display:flex;gap:.4in;align-items:center;margin-bottom:.25in;">' + logo(lg, 1.3)
          + f'<p class="statement" style="margin:0;">{q}</p></div>'
          '<div style="display:flex;gap:.4in;">' + choice("A", a) + choice("B", b) + "</div>"
          + '<div class="takeaway">Raise your hand for A or B. Write your choice and one reason on your worksheet '
          "<b>before</b> the answer is shown.</div>",
          f"SESSION {SESSION} / {no.upper()} YOUR CALL")
    slide(f"THE FOUR RULES / {no.upper()}", f"{no}: {name}",
          f'<p class="statement" style="font-size:34px;margin-bottom:.18in;">{rule}</p>'
          + two(flexcard(f"What {comp.split(',')[0].replace(' hot dog', '')} did", f'<p style="font-size:28px">{happened}</p>',
                         "card good", "WHAT HAPPENED"),
                '<div style="flex:1;">'
                + card("For Tunghai Swap", f'<p style="font-size:28px">{swap}</p>', "card", "APPLY IT")
                + card("Common mistake", f'<p style="font-size:28px">{mistake}</p>', "card bad\" style=\"margin-top:.18in", "AVOID")
                + "</div>"),
          f"SESSION {SESSION} / {no.upper()} OF 4")

# ---------- Good points and bad points ----------
PC = [
    ("GOOD POINT 1", "Growth becomes cheaper over time", "good", ["amazon"],
     "Outside sellers add millions of products without Amazon buying them first. More products bring more buyers, "
     "and more buyers bring more sellers.",
     "The loop does the work that ads would cost (Rules 1 and 2)."),
    ("GOOD POINT 2", "Customers come back by themselves", "good", ["costco"],
     "Low prices keep members coming back: about 90% renew each year, so Costco does not need to win them again.",
     "Savings go back to members (Rule 3)."),
    ("GOOD POINT 3", "Hard for a rival to copy", "good", ["dcard"],
     "Dcard started in 2011 at National Taiwan University, only for students with a university email. "
     "Students go where the posts are; a new site with no posts cannot easily win them.",
     "A strong, real arrow: more students bring more useful posts (Rule 1)."),
    ("BAD POINT 1", "Slow and costly to start", "bad", ["jet"],
     "Jet.com launched in 2015 with lower prices than Amazon, paid for with investors' money. Walmart bought it in 2016 "
     "for about $3.3 billion, but sales did not keep growing, and Walmart shut it down in 2020.",
     "Discounts paid by investors, not by savings from the loop (Rule 4 broken)."),
    ("BAD POINT 2", "One weak arrow stops the wheel", "bad", ["ofo"],
     "More bikes brought more costs, not lower costs: broken, lost, and unused bikes. "
     "In December 2018, more than 10 million users asked for their deposits back.",
     "The arrow \"more bikes lower our costs\" was never checked (Rule 1 broken)."),
    ("BAD POINT 3", "The wheel can turn backward", "bad", [],
     "<b>oBike:</b> in June 2018, the bike-sharing company suddenly stopped its service in Singapore, its home city. "
     "Users could not get back deposits of up to S$49, and about 14,000 bikes were left on the streets.",
     "When people leave, the loop runs in reverse: fewer users, less money, worse service, even fewer users (Rule 4 broken)."),
]
for label, head, kind, logos, story, why in PC:
    left = ('<div style="display:flex;flex-direction:column;gap:.3in;">' + "".join(logo(x, 2.0) for x in logos) + "</div>"
            if logos else "")
    slide(f"GOOD AND BAD POINTS / {label}", f"{label.capitalize()}: {head}",
          '<div style="display:flex;gap:.45in;align-items:flex-start;">' + left
          + '<div style="flex:1;">' + card("What happened", f'<p style="font-size:30px">{story}</p>', "card")
          + card("The lesson", f'<p style="font-size:30px">{why}</p>', f"card {kind}\" style=\"margin-top:.2in") + "</div></div>",
          f"SESSION {SESSION} / {label}")

discussion(3, 6, "Discussion 3: Tunghai Swap, good and bad points",
           "Decide what could make the Tunghai Swap wheel turn <b>faster</b>, and what could <b>stop it</b> or turn it backward. "
           "You will use these answers in Exercise 3.",
           "one good point and one bad point of your own",
           ["GOOD OR BAD POINT", "A SIMILAR COMPANY", "THE RULE THAT HELPS OR PROTECTS"],
           ["<i>Bad point: a seller sells a broken lamp, and students stop trusting the site.</i>",
            "<i>oBike: the wheel turned backward.</i>",
            "<i>Rule 1: \"more sellers bring more buyers\" is true only if the items are good, so buyers rate every seller.</i>"],
           [36, 24, 40], where="<b>My good point</b> and <b>My bad point</b> rows")

# ---------- Tools ----------
TOOLS = [
    ("Tool 1", "Loop check (Rule 1)",
     "Write each step of the loop. For each arrow write <b>\"because ...\"</b> If you cannot finish the sentence, the arrow is weak.",
     "\"More books lead to more buyers, because students can find the book they need.\" <b>Strong.</b><br>"
     "\"More buyers lead to lower costs, because ...\" If you cannot say why: <b>weak</b>."),
    ("Tool 2", "Push point (Rule 2)",
     "Which step, if it grows, helps <b>every other step</b>? It is usually what customers feel first.",
     "The number of books. More books bring buyers, buyers bring sellers, and sellers bring more books."),
    ("Tool 3", "Stop check (Rules 1 and 4)",
     "What could <b>stop the wheel</b> or turn it backward? For each danger, write one action that protects the wheel.",
     "Danger: a few sellers sell broken items, and buyers stop coming. Action: buyers rate every seller; "
     "sellers with low ratings cannot post."),
    ("Tool 4", "Trade-off and decision rule (from Session 2.1)",
     "<b>Trade-off:</b> what you give up to get something you value more. <b>Decision rule:</b> a number, a time, "
     "and an action that would change your decision.",
     "We give up fee income (posting stays free) to get more books quickly. \"If fewer than 200 items are posted by the end "
     "of the first term, we will ask each department's student club to post its members' old books.\""),
]
for i, (no, name, q, ex) in enumerate(TOOLS, 1):
    slide(f"BEFORE THE EXERCISES / {no.upper()}", f"{no}: {name}",
          two(flexcard("The question to ask", f"<p>{q}</p>", "card", "THINKING TOOL"),
              flexcard("Example: Tunghai Swap", f"<p>{ex}</p>", "card good", "WHAT IT LOOKS LIKE")),
          f"SESSION {SESSION} / TOOL {i} OF 4")

# ---------- Exercise 1 ----------
slide("EXERCISE 1 / EASY / 10 MIN / WORKSHEET PART 7", "Is the arrow strong or weak?",
      task("Finish each sentence with <b>because ...</b> Then decide: <b>strong</b> or <b>weak</b>? "
           "If you cannot finish the sentence, the arrow is weak (Tool 1).")
      + table(["ARROW", "BECAUSE ...", "STRONG OR WEAK?"],
              [["<i>Example: a video site: more viewers lead to more video makers</i>",
                "<i>video makers go where they can earn money from many viewers</i>", "<i>Strong</i>"],
               ["(a) A food delivery app: more restaurants lead to more customers", "", ""],
               ["(b) A small bakery: more customers lead to lower flour prices (it buys 20 kg a week)", "", ""],
               ["(c) A language app: more learners lead to better lessons", "", ""],
               ["(d) A clothing shop: more ads lead to more loyal customers", "", ""]],
              [46, 36, 18], fs=26),
      "EXERCISE 1 / WORKSHEET")

# ---------- Exercise 2 ----------
LI = '<li style="font-size:28px;line-height:1.25;margin-top:.07in;">'
slide("EXERCISE 2 / MEDIUM / 20 MIN / WORKSHEET PART 8", "Fix NoteHub's flywheel plan",
      task("For each of the six plan points: good or bad? Which rule? Fix every bad point in one sentence. "
           "Then warn the CEO about the most dangerous point.")
      + two(flexcard("NoteHub", ul(["An app where university students share and sell class notes.",
                                     "<b>5,000</b> readers, but only <b>200</b> note writers.",
                                     "Readers: \"There are no notes for my courses.\"",
                                     "CEO <b>Megan Carter</b> has <b>$20,000</b> from investors."]),
                     "card", "SCENARIO"),
            flexcard("Megan's plan", '<ol style="margin:0;padding-left:.35in;">'
                     + LI + "All $20,000 on Instagram ads for more readers.</li>"
                     + LI + "50% off all notes for one month.</li>"
                     + LI + "Writers get 70% of each sale and a free photo-to-notes tool.</li>"
                     + LI + "Lower note prices when costs per sale fall.</li>"
                     + LI + "Anyone uploads any notes, with no check: &ldquo;more notes always bring more readers.&rdquo;</li>"
                     + LI + "Only investors' money, no plan for when it runs out.</li></ol>", "card", "SIX POINTS")),
      "EXERCISE 2 / SCENARIO")

slide("EXERCISE 2 / STEP 2", "Warn the CEO",
      task("Copy the template and replace every [bracket]. The example uses a different business.")
      + two(tbox("TEMPLATE", "The most dangerous point is [number], because [what could happen to readers or writers].\n"
                             "It breaks [rule], so we should [your fix]."),
            tbox("WORKED EXAMPLE: A RIDE APP",
                 "The most dangerous point is the free cars, because drivers would wait for hours with no riders "
                 "and then leave. It breaks Rule 2, so we should spend the money on bringing riders.")),
      "EXERCISE 2 / TEMPLATE AND WORKED EXAMPLE")

# ---------- Exercise 3 ----------
slide("EXERCISE 3 / HARD / 30 MIN / WORKSHEET PART 9", "Start the Tunghai Swap wheel",
      task("Write a plan to start the Tunghai Swap wheel. <b>Step 1:</b> fill in the plan. "
           "<b>Step 2:</b> write a 3-bullet memo to the president of the Tunghai Student Association. "
           "<b>Step 3:</b> present it in 2 minutes.")
      + table(["STEP 1: QUESTION", "USE"],
              [["1. Draw the loop: four steps", "Tool 1; your worksheet Part 3"],
               ["2. Your weakest arrow, and why", "Tool 1"],
               ["3. Your push point, and what you will do there", "Tool 2"],
               ["4. What could stop the wheel, and how you protect it", "Tool 3; your worksheet Part 6"]], [66, 34], fs=29),
      "EXERCISE 3 / PLAN")

slide("EXERCISE 3 / STEP 2", "Write a 3-bullet memo (Tool 4)",
      '<div class="small-label">TEMPLATE</div>' + tmpl(
          "To: The President, Tunghai Student Association\n"
          "1. Decision and evidence: We should push [push point] by [action] because [the rule it follows] "
          "and [one problem from Discussion 1 that it solves].\n"
          "2. Biggest risk and trade-off: The wheel could stop if [risk]. We give up [what we lose] to gain [what we win].\n"
          "3. Next step and decision rule: In the next three months we will [one action] and measure [one number]. "
          "We will change this decision if [result].")
      + '<div class="takeaway"><b>Step 3:</b> give a 2-minute presentation using your three bullets.</div>',
      "EXERCISE 3 / MEMO TEMPLATE")

slide("EXERCISE 3 / WORKED EXAMPLE", "NoteHub: push the number of notes",
      tmpl("To: Megan Carter, CEO, NoteHub\n"
           "1. Decision and evidence: We should push the number of notes by giving writers 70% and a free photo tool, "
           "because the push must be the step readers need (Rule 2): readers say there are no notes for their courses.\n"
           "2. Biggest risk and trade-off: The wheel could stop if copied or poor notes make readers leave. "
           "We give up some speed and check every new note to keep readers' trust.\n"
           "3. Next step and decision rule: In the next three months we will invite 300 writers and count the courses that "
           "have notes. We will change the plan if fewer than 100 new courses have notes by then."),
      "EXERCISE 3 / WORKED EXAMPLE")

# ---------- Wrap-up ----------
slide("WRAP-UP / SUCCESS CHECK", "Can you do these three things?",
      '<div class="flow" style="grid-template-columns:repeat(3,1fr);">'
      '<div class="card"><div class="n">01</div><p>Draw a business\'s flywheel and check each arrow with "because ...".</p></div>'
      '<div class="card"><div class="n">02</div><p>Find the push point that turns the whole wheel.</p></div>'
      '<div class="card"><div class="n">03</div><p>Compare the good and bad points of a flywheel, and write a decision rule.</p></div></div>'
      '<div class="takeaway">Submit: on the web worksheet, click <b>Save as PDF</b>. File name format: '
      "<b>StudentID_FirstName_Flywheel.pdf</b> (for example, s12345678_Kevin_Flywheel.pdf). "
      "Upload the PDF to iLearn by the end of class.</div>",
      f"SESSION {SESSION} / WRAP-UP")

slide("REFERENCES", "Sources",
      "".join(f'<p class="ref" style="font-size:22px;margin-bottom:.08in;">{r}</p>' for r in [
          "Collins, J. (2019). Turning the Flywheel: A Monograph to Accompany Good to Great. Harper Business.",
          "Amazon.com, Inc. (2023). Form 10-K for fiscal year 2022 (segment operating income).",
          "CNN Money (2018, April 28). Amazon Prime timeline. Marketplace Pulse. Amazon third-party seller share.",
          "Costco Wholesale Corporation (2025). Form 10-K for fiscal year 2025 (membership fees and renewal rates).",
          "Fox Business. Why Costco hot dogs have kept $1.50 price tag since 1985.",
          "Taipei Times (2019, July 8). Dcard: a forum for university students.",
          "Axios (2020, May 20). Walmart grounds Jet.com, but the $3.3 billion acquisition still paid off.",
          "Caixin Global (2018, December 17). Frustrated shared-bike riders go to ofo in search of refunds.",
          "Phys.org (2018, July). Embattled bike-sharing firm oBike told to refund deposits."]),
      f"SESSION {SESSION} / REFERENCES")

# ---------- Answer keys ----------
slide("ANSWER KEY", "Answers to the activities and exercises",
      '<p class="statement" style="font-weight:400;">Open these slides only after you finish. '
      "Compare your answers and reasons, and ask about any difference.</p>",
      f"SESSION {SESSION} / ANSWER KEY")

slide("ANSWER KEY / YOUR CALL AND EXERCISE 1", "Your call and Exercise 1",
      '<div class="card good">' + ul([
          "<b>Your call:</b> ofo chose <b>A</b> and failed. Amazon (twice) and Costco chose <b>B</b>. "
          "Any choice is fine if your reason uses the rule.",
          "<b>(a) Strong:</b> more choice brings more customers. <b>(b) Weak:</b> 20 kg a week is too little to get better prices.",
          "<b>(c) Strong:</b> more learners give more practice data, which improves lessons (Session 2.1).",
          "<b>(d) Weak:</b> ads bring visitors, but loyalty comes from good products and service; the effect stops when the ads stop."]) + "</div>",
      "ANSWER KEY 1 OF 3")

slide("ANSWER KEY / EXERCISE 2", "NoteHub: four bad points, two good",
      '<div class="card good">' + ul([
          "<b>1 Bad, Rule 2:</b> readers already lack notes; push notes, not readers. "
          "<b>2 Bad, Rule 4:</b> the discount ends, and readers who came for it leave.",
          "<b>3 Good, Rule 2:</b> fair share and an easy tool bring more notes. <b>4 Good, Rule 3:</b> savings go back to readers.",
          "<b>5 Bad, Rule 1:</b> \"more notes bring more readers\" only for good notes; check and rate notes. "
          "<b>6 Bad, Rule 4:</b> plan how long the money lasts; start steady income.",
          "Most dangerous: usually <b>1</b> (all the money goes to the wrong step), though 5 or 6 can be argued well."]) + "</div>",
      "ANSWER KEY 2 OF 3")

slide("ANSWER KEY / EXERCISE 3", "What a strong Tunghai Swap plan looks like",
      '<div class="card good">' + ul([
          "A closed loop: more books &rarr; more buyers &rarr; more sellers &rarr; more books.",
          "An honest weak arrow, such as trust between students; protected by seller ratings or meeting points on campus (Rule 1).",
          "Pushes the number of items (easy posting, help from seniors or clubs), not ads (Rule 2); keeps posting free and starts cheaply (Rules 3 and 4).",
          'Decision rule: "If fewer than 200 items are posted by the end of the first term, we will ask each department\'s student club to post its members\' old books."']) + "</div>",
      "ANSWER KEY 3 OF 3")


def slide_refs():
    """Slides each worksheet part should look at (read by build_session_5_1_worksheet_web.py)."""
    def nums(pred):
        return [i for i, sl in enumerate(slides, 1) if pred(sl[0], sl[1])]

    def span(xs):
        return f"{xs[0]}" if len(xs) == 1 else f"{xs[0]}–{xs[-1]}"

    def pages(xs):
        return ("slide " if len(xs) == 1 else "slides ") + span(xs)
    part = {n: nums(lambda e, t, n=n: f"WORKSHEET PART {n}" in e) for n in range(1, 10)}
    problem = nums(lambda e, t: e == "THE PROBLEM")
    wheels = nums(lambda e, t: e.startswith("BIG COMPANIES"))
    rules = nums(lambda e, t: e.startswith("THE FOUR RULES / RULE"))
    goodbad = nums(lambda e, t: e.startswith("GOOD AND BAD POINTS"))
    tools = nums(lambda e, t: e.startswith("BEFORE THE EXERCISES"))
    ex2 = nums(lambda e, t: e.startswith("EXERCISE 2"))
    ex3 = nums(lambda e, t: e.startswith("EXERCISE 3"))
    return {
        "1": f"{pages(part[1])} (warm-up)",
        "2": f"{pages(problem + part[2])} (the problem and Discussion 1)",
        "3": f"{pages(part[3])} (Discussion 2)",
        "4": f"{pages(wheels + part[4])} (big companies' wheels and the activity)",
        "5": f"slides {', '.join(map(str, part[5]))} (one choice before each rule)",
        "6": f"{pages(goodbad)} (good and bad points) and {pages(part[6])} (Discussion 3)",
        "7": f"{pages(part[7])} (the arrows) and slide {tools[0]} (Tool 1)",
        "8": f"{pages(ex2)} (NoteHub's plan and the template) and slides {', '.join(map(str, rules))} (the four rules)",
        "9": f"{pages(ex3)} (task, memo template, worked example) and {pages(tools)} (the four tools)",
    }


if __name__ == "__main__":
    Path(__file__).resolve().parent.parent.joinpath("slides", "session_5_1_refs.json").write_text(
        json.dumps(slide_refs(), indent=1, ensure_ascii=False), encoding="utf-8")
    build(slides, SESSION, TITLE)
