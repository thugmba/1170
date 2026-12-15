"""Build the Session 5.2 lecture deck (HTML + PDF) for course 1170.

Usage: python3 scripts/build_session_5_2_diagrams.py && python3 scripts/build_session_5_2_deck.py
       (run before build_session_5_2_worksheet_web.py)
Session 5.2 is the interactive version of Session 4.2 (Ecosystem Lock-In). Same style as the Session 5.1 deck.
Order follows 1170.md: key question -> warm-up -> problem -> Discussions 1-2 -> concept -> big companies
-> rules (Your call + timeline) -> good and bad points -> value-or-trap map -> Discussion 3 -> tools -> exercises.
Answer keys go to the end. Writes slides/session_5_2_refs.json: the slides each worksheet part should look at.
"""
from pathlib import Path
import json
import re
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_session_2_1_deck import card, ul, tmpl  # noqa: E402
from build_session_2_2_deck import two, flexcard, tbox, term, build  # noqa: E402

SESSION = "5.2"
TITLE = "The Ecosystem Lock-In Strategy"
KEYQ = "If leaving were easy, would the customer still stay?"
slides = []


def slide(eyebrow, title, body, footer):
    slides.append((re.sub(r"^\d+\. ", "", eyebrow), title, body, footer))


def logo(name, h=1.1):
    return (f'<img src="../assets/images/logo_{name}.png" alt="{name} logo" '
            f'style="height:{h}in;width:{h}in;object-fit:contain;flex:none;">')


def fig(name, h=6.0):
    """Diagram PNG at an explicit size: height h inches, width from the image ratio (max 14.2in)."""
    from PIL import Image
    w0, h0 = Image.open(Path(__file__).resolve().parent.parent / "assets" / f"session_5_2_{name}.png").size
    w = min(14.2, h * w0 / h0)
    return (f'<img src="../assets/session_5_2_{name}.png" alt="{name}" '
            f'style="width:{w:.2f}in;height:{w * h0 / w0:.2f}in;display:block;margin:0 auto;flex:none;">')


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


def keybox(big=False):
    fs = 40 if big else 34
    return ('<div class="card" style="border-left:10px solid #991b1b;padding:.3in .4in;">'
            f'<p style="font:700 {fs + 8}px/1.25 \'Times New Roman\';color:#172033;margin:0 0 .2in;">&ldquo;{KEYQ}&rdquo;</p>'
            f'<p style="font-size:{fs - 4}px;line-height:1.4;margin:0;">Yes: lock-in by <b style="color:#2f6b47;">value</b>. '
            f'No: lock-in by a <b style="color:#991b1b;">trap</b>.</p></div>')


# ---------- Cover, key idea, how we work ----------
slide(f"MODULE 5 / INTERACTIVE SESSIONS / SESSION {SESSION}", "",
      f'<p style="margin:0;font:700 64px/1.05 \'Times New Roman\';color:#172033;">{TITLE}</p>'
      '<p style="margin:.12in 0 .2in;font:400 32px/1.3 \'Times New Roman\';color:#354052;">'
      "Why is it so hard to leave your game console or phone, and is that good for you?</p>"
      + fig("cover_playstation", 5.3),
      "COURSE 1170 / DIGITAL TRANSFORMATION &amp; PLATFORM STRATEGY")

slide("PRACTICE / ALONE / 5 MIN", "Visualize your campus problem with AI",
      two(flexcard("Steps", '<ol style="margin:0;padding-left:.35in;font-size:25px;line-height:1.4;">'
                   "<li><b>Write</b> one problem you had with a product or service at school.</li>"
                   "<li><b>Create</b> an image of it with AI (next slide).</li>"
                   "<li><b>Download</b> the image.</li>"
                   "<li><b>Put</b> it in the class slides: your name, your sentence, and your image.</li></ol>",
                   "card", "WHAT TO DO"),
          flexcard("Must have: 4 parts in one sentence",
                   '<table style="width:100%;border-collapse:collapse;font-size:24px;line-height:1.3;">'
                   '<tr><td style="padding:.05in .1in;width:1.7in;"><b style="color:#991b1b;">1. Where</b></td><td>the place</td></tr>'
                   '<tr><td style="padding:.05in .1in;"><b style="color:#991b1b;">2. When</b></td><td>the time</td></tr>'
                   '<tr><td style="padding:.05in .1in;"><b style="color:#991b1b;">3. What</b></td><td>the product or service you used</td></tr>'
                   '<tr><td style="padding:.05in .1in;"><b style="color:#991b1b;">4. Problem</b></td><td>what was annoying</td></tr></table>'
                   '<p style="font-size:23px;line-height:1.4;margin:.15in 0 0;"><i>Example: At the College of Management (<b>where</b>), '
                   "at lunchtime (<b>when</b>), buying a lunch box (<b>what</b>) means a long line (<b>problem</b>).</i></p>",
                   "card good", "HOW TO WRITE IT")),
      f"SESSION {SESSION} / PRACTICE")

slide("PRACTICE / HOW TO USE GOOGLE", "Create an image with Google",
      '<div style="display:flex;gap:.45in;align-items:center;">'
      '<img src="../assets/session_5_2_google_create_images.png" alt="Google: click + and choose Create images" '
      'style="width:7.6in;flex:none;border:2px solid #c9c2b6;border-radius:.1in;">'
      '<div style="flex:1;">' + ul([
          "Open <b>google.com</b> in Chrome and sign in with your Google account.",
          "Click <b>+</b> at the left of the search box.",
          "Under <b>Tools</b>, choose <b>Create images</b> (red box).",
          "Describe your picture and press <b>Enter</b>.",
          "Not happy? Type a change, for example \"make the room brighter\".",
          "Download the image, then put it in the class slides."]).replace(
          "<ul>", '<ul style="font-size:27px;line-height:1.4;">')
      + "</div></div>",
      f"SESSION {SESSION} / PRACTICE")

slide("", "",
      '<img src="../assets/session_5_2_practice_example.png" alt="Example page: a student\'s sentence about long lunch-box lines at the College of Management, with a picture of the line" '
      'style="display:block;margin:0 auto;height:7.4in;border:2px solid #c9c2b6;border-radius:.1in;">',
      f"SESSION {SESSION} / PRACTICE")

slide("THIS SESSION IN ONE SENTENCE", "Keep customers with value, not with traps",
      '<p class="para" style="font-size:34px;">Keep customers by making <b>your own products</b> work better together, '
      "but keep them with value that makes them <i>want</i> to stay even when leaving is easy. "
      "Keep them with traps, and customers and regulators will fight back.</p>"
      '<div class="small-label" style="margin-top:.3in;">THE KEY QUESTION FOR TODAY</div>' + keybox(True),
      f"SESSION {SESSION} / THE KEY IDEA")

slide("HOW WE WORK TODAY", "Discuss in pairs, write on the web worksheet",
      ul(["<b>Open:</b> on the course page (Session 5.2), click <b>Open the Worksheet</b>. It opens as a web page.",
          "<b>Write:</b> type in the <b>yellow boxes</b>. Your answers stay in this browser while you work.",
          "<b>Discussions:</b> talk with the classmate next to you (pairs). First write your own ideas, then add your partner's different ideas.",
          "<b>Presenting:</b> the teacher asks some students to present from their own worksheet, so finish every part.",
          "<b>Real or imagined?</b> The <b>Tunghai library app</b> and every company are <u>real</u>. Only <b>GymPal</b> is "
          "<u>imagined</u>. Ideas for growing the app are <u>your</u> ideas."]).replace(
          "<ul>", '<ul style="font-size:36px;line-height:1.5;">'),
      f"SESSION {SESSION} / CLASS RULES")

# ---------- Warm-up ----------
slide("WARM-UP / ALONE / 4 MIN / WORKSHEET PART 1", "Your campus day",
      '<p class="statement">List every card and app you use on campus in one normal day. '
      "Circle the <u>most annoying</u> one, and write why.</p>"
      + card("Example", '<p style="font-size:30px">Student card, EasyCard, LINE Pay, iLearn, library website / '
             "most annoying: the library website: I log in again every time I book a seat.</p>", "card", "WHAT YOU WRITE")
      + '<div class="takeaway">Keep your answer: your most annoying card or app starts Discussion 1.</div>',
      f"SESSION {SESSION} / WARM-UP 1")

slide("WARM-UP / ALONE / 4 MIN / WORKSHEET PART 1", "The service you cannot leave",
      '<div style="display:flex;gap:.5in;margin:.05in 0 .3in;">'
      + logo("apple", 1.2) + logo("samsung", 1.2) + logo("google", 1.2) + logo("line", 1.2) + logo("starbucks", 1.2) + "</div>"
      + '<p class="statement">Name the phone, app, or service you would find hardest to leave. '
      "Write <u>what keeps you there</u>, and <u>what you would lose</u> if you left.</p>"
      + table(["SERVICE", "WHAT KEEPS ME THERE", "WHAT I WOULD LOSE"],
              [["<i>iPhone</i>", "<i>My photos are in iCloud, and my AirPods switch to my MacBook by themselves.</i>",
                "<i>The apps I paid for and my iMessage chats, which do not move to Android.</i>"]], [16, 42, 42], fs=27)
      + '<div class="takeaway">Keep your answer: you will map it in Part 4.</div>',
      f"SESSION {SESSION} / WARM-UP 2")


# ---------- The problem ----------
def side(who, qs):
    return (f'<div class="card" style="padding:.14in .2in;flex:1;"><h3 style="font-size:30px;margin:0 0 .06in;">{who}</h3>'
            f'<p style="font-size:25px;line-height:1.3;">{qs}</p></div>')


slide("THE PROBLEM", "A real Tunghai app that few students use",
      two(flexcard("東海大學圖書館 (Tunghai University Library app)", ul([
              "Search the library's books, and see library news.",
              "After you log in: check your loans, reserve books, and renew them."]), "card", "WHAT IT DOES"),
          flexcard("On Google Play (checked December 2026)", ul([
              "<b>1K+</b> downloads",
              "<b>3.2 stars</b> from only <b>5</b> reviews",
              "Last update: <b>November 17, 2016</b>"]), "card bad", "THE NUMBERS"))
      + '<div class="takeaway">Most students use the library website, the plastic card, and iLearn separately, '
        "and wait in line for lunch. Each campus service has its own card, app, or website.</div>",
      f"SESSION {SESSION} / THE PROBLEM")

slide("THE PROBLEM / TRY IT / 5 MIN", "Try the library app yourself",
      ul(["On an Android phone, open <b>Google Play</b> and install <b>東海大學圖書館</b>.",
          "Search for <b>one book</b> you need this term.",
          "No Android phone? Use your partner's."]).replace("<ul>", '<ul style="font-size:36px;line-height:1.6;">')
      + '<div class="takeaway">Ask yourself: would you open it again next week? Why or why not?</div>',
      f"SESSION {SESSION} / THE PROBLEM")

slide("THE PROBLEM / THE BIG IDEA", "Grow it into one app for campus life",
      '<p class="statement">The university owns the library, iLearn, the student ID, and the cafeterias. '
      "What if one Tunghai app joined them in one account?</p>"
      '<div class="card bad" style="padding:.25in .4in;margin-top:.2in;"><div class="small-label" style="color:#991b1b;">A TEAMMATE\'S QUICK FIX</div>'
      '<p style="font:400 34px/1.35 \'Times New Roman\';margin:.05in 0 0;">'
      "&ldquo;From next term, you can renew books and pay for lunch <b>only</b> in the Tunghai app, and students who do not "
      "use the app pay <b>double late fines</b>.&rdquo;</p></div>"
      '<p class="statement" style="margin:.2in 0 .15in;">Usage would jump. Would you be happy? Think as a student, from four sides:</p>'
      '<div style="display:flex;gap:.16in;">'
      + side("Convenience", "Is it faster than what you use now?")
      + side("My records", "Can you take your borrowing history and records with you?")
      + side("Money", "Do you save money or time, or pay more?")
      + side("Freedom", "Can you still choose another way?") + "</div>",
      f"SESSION {SESSION} / THE PROBLEM")

slide("THE PROBLEM / BEFORE AND AFTER", "What if Tunghai's services worked together?",
      fig("before_after", 6.2),
      f"SESSION {SESSION} / THE PROBLEM")

discussion(1, 2, "Discussion 1: Why do students not use the library app?",
           "Name the real reasons students ignore the app and juggle separate campus tools, from four sides: <b>convenience, my records, money, and freedom</b>. "
           "Start from what you saw when you tried the app. You will fix these problems in Discussion 2.",
           "your own two problems",
           ["MY PROBLEM AS A STUDENT", "SIDE"],
           ["<i>I already search on the library website on my laptop, so I never needed an app.</i>", "<i>Convenience</i>"],
           [72, 28])

discussion(2, 3, "Discussion 2: What would make you stay, by your own choice?",
           "Fix each problem from Discussion 1 by <b>joining two Tunghai services in one app</b> (library, iLearn, student ID, lunch), so that each works better "
           "because of the other. Then answer honestly: would you stay because it is better, or only because leaving is hard?",
           "a fix for each of your two problems",
           ["MY PROBLEM (DISCUSSION 1)", "MY FIX: WHICH TWO SERVICES WORK TOGETHER", "WHAT I GET", "STAY BY CHOICE?"],
           ["<i>I find my readings in iLearn, then search the library again.</i>",
            "<i>iLearn + library: each reading list shows which books are on the shelf and reserves one in one tap.</i>",
            "<i>I save 10 minutes before every report.</i>", "<i>Yes: it is simply faster.</i>"], [24, 36, 20, 20])

# ---------- Concept ----------
slide("YOU JUST DESIGNED AN ECOSYSTEM", "Your Discussion 2 table is an ecosystem",
      table(["IN YOUR TABLE", "THE STRATEGY WORD"],
            [["Which two services work together", "<b>Better together</b> (Rule 1)"],
             ["Would I stay by choice?", "The test of <b>value or trap</b> (Rule 3)"],
             ["The teammate's quick fix", "A <b>trap</b>: students stay because leaving is punished"]], [50, 50], fs=32)
      + '<div class="takeaway" style="margin-top:.35in;">' + KEYQ + "</div>",
      f"SESSION {SESSION} / FROM YOUR IDEAS TO THE STRATEGY")

slide("THE STRATEGY IN ONE PARAGRAPH", f"What is the {TITLE[4:]}?",
      '<p class="para">Keep customers by joining a company\'s <b>own</b> products and services so that each one works better '
      "with the company's other products than it would alone: one account, one set of data, one design. Every extra product "
      "a customer buys from the company makes leaving more costly: they would lose convenience, data, or benefits. "
      "The company then earns steady money from services used every month.</p>"
      '<div class="takeaway">It works only when customers stay because of value. Trap customers or treat partners '
      "unfairly, and customers leave angry and regulators step in.</div>",
      f"SESSION {SESSION} / STRATEGY OVERVIEW")

slide("WORDS YOU NEED FIRST", "Ecosystem, lock-in, switching cost",
      term("Ecosystem (of products)", "One company's products and services that share one account, one set of data, and one design.",
           "the library, iLearn, the student ID, and lunch orders, joined in one Tunghai app.")
      + term("Lock-in", "Customers keep using one company because leaving would cost them something.",
             "a student keeps the Tunghai app because all their reading lists and reminders are there.")
      + term("Switching cost", "What a customer loses by moving to a rival: money, time, data, or benefits.",
             "buying apps again, learning a new phone, and losing saved chats."),
      f"SESSION {SESSION} / KEY TERMS 1 OF 2")

slide("WORDS YOU NEED FIRST", "Value or trap, services revenue, regulator",
      term("Lock-in by value / by trap", "By value: customers stay for a real benefit. By trap: leaving is made hard or punished.",
           "a reminder that renews a book in one tap is value; double late fines for not using the app are a trap.")
      + term("Services revenue", "Money earned again and again from services, on top of selling products.",
             "Microsoft 365 or Apple's iCloud storage, paid every month or every year.")
      + term("Regulator", "A government body that makes sure companies follow the law and compete fairly.",
             "the European Commission, or the U.S. Federal Trade Commission (FTC)."),
      f"SESSION {SESSION} / KEY TERMS 2 OF 2")

# ---------- Big companies ----------
ECOS = [("apple", "Apple", "iPhone, Mac, iPad, Apple Watch, AirPods; one Apple account and iCloud",
         "Photos and files on every device; AirPods that switch by themselves; an Apple Watch works only with an iPhone"),
        ("samsung", "Samsung", "Galaxy phone, tablet, watch, and Buds; one Samsung account",
         "Buds that switch between Galaxy devices; a Galaxy Watch does not work with an iPhone"),
        ("google", "Google", "Android, Gmail, Drive, Photos, YouTube; one Google account",
         "Little: most Google services also work on an iPhone or any computer"),
        ("line", "LINE", "Chats, stickers, LINE Pay, and LINE Points in one app",
         "Your friends and groups, the stickers you bought, and your points"),
        ("starbucks", "Starbucks", "Order ahead, pay, and collect stars in one app",
         "Your stars and the money loaded in the app")]
slide("BIG COMPANIES' ECOSYSTEMS", "The last column is the price of leaving",
      '<table style="table-layout:fixed;"><colgroup><col style="width:9%"><col style="width:13%"><col style="width:39%"><col style="width:39%"></colgroup>'
      "<tr><th></th><th>COMPANY</th><th>ITS OWN PRODUCTS THAT WORK TOGETHER</th><th>WHAT YOU WOULD LOSE IF YOU LEFT</th></tr>"
      + "".join(f'<tr><td style="padding:.03in;">{logo(k, .7)}</td><td style="font-size:26px;"><b>{n}</b></td>'
                f'<td style="font-size:24px;">{d}</td><td style="font-size:24px;">{c}</td></tr>' for k, n, d, c in ECOS)
      + "</table>",
      f"SESSION {SESSION} / REAL COMPANIES")

slide("BIG COMPANIES' ECOSYSTEMS / APPLE", "Apple: one account, the company's own products",
      fig("hub_spoke", 6.3),
      f"SESSION {SESSION} / APPLE'S ECOSYSTEM")

slide("ACTIVITY / ALONE / 3 MIN / WORKSHEET PART 4", "Map your own lock-in",
      '<p class="statement">Go back to the service you cannot leave (warm-up, Part 1).</p>'
      + ul(["Write <b>three things</b> you would lose if you left.",
            "Mark each one <b>value</b> (a benefit you enjoy) or <b>trap</b> (a punishment for leaving)."]).replace(
          "<ul>", '<ul style="font-size:34px;line-height:1.5;">')
      + table(["WHAT I WOULD LOSE (EXAMPLE: IPHONE)", "VALUE OR TRAP?"],
              [["<i>My photos appear on my MacBook by themselves.</i>", "<i>Value</i>"],
               ["<i>The apps I paid for cannot move to Android.</i>", "<i>Trap</i>"]], [70, 30], fs=27),
      f"SESSION {SESSION} / ACTIVITY")

# ---------- Rules with Your call ----------
RULES = [
    ("Rule 1", "Make your products better together", "apple", "Apple Watch, 2015",
     "Apple is about to sell its first smartwatch.",
     "Make it work with Android phones too, so that many more people can buy it.",
     "Make it work only with an iPhone, and design the two to work very closely together.",
     "Apple chose <b>B</b>: an Apple Watch still needs an iPhone. Since <b>2016</b> the watch unlocks the owner's Mac; "
     "since <b>2021</b> it unlocks the iPhone when the owner wears a mask. Moving to Android loses these jobs.",
     "Each of your products should work better when the customer also uses <b>your other products</b>: one account, "
     "shared data, no extra steps.",
     "Join the student ID and the library: one tap books a seat, opens the gate, and lends a book.",
     "Selling many products that only share a logo.",
     "Give each new product a clear job for the products the customer already owns from you.", "tl_apple_watch"),
    ("Rule 2", "Turn one sale into a monthly habit", "microsoft", "Microsoft Office, 2013",
     "Microsoft sells Office (Word, Excel, PowerPoint) in a box: pay once, use it for years.",
     "Keep selling it once, in a box.",
     "Sell it as a yearly plan ($99.99) with online storage for your files, on up to five computers.",
     "Microsoft chose <b>B</b> in January 2013, and still sold the box for people who wanted it. "
     "By June 2025: <b>89.0 million</b> consumer subscribers who pay every year, with their files in Microsoft's cloud.",
     "A product is sold once. A service is used every week, earns money every month, and brings the customer back.",
     "Add services students use every week: due-date reminders, seat booking, lunch orders. Not a news page opened once.",
     "Adding a service customers do not value, just to charge a monthly fee.",
     "A one-time sale ends at the checkout. A weekly service brings money, and the customer, back.", "tl_microsoft"),
    ("Rule 3", "Win with value, not with traps", "hp", "HP printers, 2016",
     "Many HP printer owners buy cheaper ink cartridges from other companies.",
     "Send a software update that makes other companies' cartridges stop working.",
     "Keep accepting them, and win buyers with better ink or a cheaper ink plan.",
     "HP chose <b>A</b>. In September 2016, printers called other cartridges &ldquo;damaged.&rdquo; After complaints, "
     "HP said sorry and offered a fix. In 2018 it agreed to pay <b>$1.5 million</b> to settle a U.S. class action.",
     "Customers should stay because your ecosystem is better, not because leaving is painful. "
     "Let them take their own data with them.",
     "Keep the website and the plastic card working, the same fines for everyone, and let students download their records.",
     "Blocking data export or other brands, or making cancelling hard.",
     "A trap keeps customers for a while, but it loses their trust for years.", "tl_hp"),
    ("Rule 4", "Play fair with partners: regulators are watching", "spotify", "Apple and music apps, Europe",
     "When an app sells a plan inside its iPhone app, Apple keeps up to 30%. So music apps such as Spotify sell more cheaply "
     "on their own websites. Apple's rule: inside the app, you may not say the website is cheaper, or link to it.",
     "Keep this rule. iPhone users must find the cheaper price by themselves.",
     "Drop this rule. Let music apps tell users about the cheaper price and link to their website.",
     "Apple chose <b>A</b>. In March 2024 the European Commission said the rule was unfair to music apps and to users, "
     "who paid more than they needed to: a fine of <b>more than &euro;1.8 billion</b>, and the rule must go. "
     "<i>Not only music: in 2018 Netflix stopped selling plans in its iPhone app, and could not even say where to join.</i>",
     "When millions of customers live inside your ecosystem, other companies must go through you. "
     "Using that power unfairly brings fines and new laws.",
     "Every campus shop or club in the app pays the same small, clear fee, and may also take LINE Pay.",
     "Blocking partners from telling customers about better offers, or charging very high fees.",
     "The bigger your ecosystem, the more fairly you must treat the companies inside it.", "tl_eu_apple"),
]


def choice(letter, text):
    return (f'<div class="card" style="flex:1;"><div style="font:700 60px \'Times New Roman\';color:#991b1b;">{letter}</div>'
            f'<p style="font-size:32px;">{text}</p></div>')


for no, name, lg, comp, q, a, b, happened, rule, tp, mistake, lesson, tl in RULES:
    slide(f"{no.upper()} / YOUR CALL / WORKSHEET PART 5", f"Your call: {comp}",
          '<div style="display:flex;gap:.4in;align-items:center;margin-bottom:.25in;">' + logo(lg, 1.2)
          + f'<p class="statement" style="margin:0;font-size:{30 if len(q) > 150 else 36}px;">{q}</p></div>'
          '<div style="display:flex;gap:.4in;">' + choice("A", a) + choice("B", b) + "</div>"
          + '<div class="takeaway">Raise your hand for A or B. Write your choice and one reason on your worksheet '
          "<b>before</b> the answer is shown.</div>",
          f"SESSION {SESSION} / {no.upper()} YOUR CALL")
    slide(f"THE FOUR RULES / {no.upper()}", f"{no}: {name}",
          f'<p class="statement" style="font-size:31px;margin-bottom:.16in;">{rule}</p>'
          + two(flexcard("What happened", f'<p style="font-size:25px">{happened}</p>', "card good", "THE REAL RESULT"),
                '<div style="flex:1;">'
                + card("For the Tunghai app", f'<p style="font-size:26px">{tp}</p>', "card", "APPLY IT")
                + card("Common mistake", f'<p style="font-size:26px">{mistake}</p>', "card bad\" style=\"margin-top:.16in", "AVOID")
                + "</div>")
          + f'<div class="takeaway"><b>Lesson:</b> {lesson}</div>',
          f"SESSION {SESSION} / {no.upper()} OF 4")
    slide(f"THE FOUR RULES / {no.upper()} / TIMELINE", f"{comp.split(',')[0]}: what happened, step by step",
          fig(tl, 5.6), f"SESSION {SESSION} / {no.upper()} TIMELINE")

# ---------- Good points and bad points ----------
PC = [
    ("GOOD POINT 1", "Customers get a real benefit", "good", "apple",
     "Photos, messages, and files appear on all of a customer's Apple devices through iCloud, and AirPods switch from iPhone "
     "to Mac by themselves. In early 2024, Apple said it had more than <b>2.2 billion</b> active devices.",
     "Products that are better together (Rule 1)."),
    ("GOOD POINT 2", "Customers come back by themselves", "good", "starbucks",
     "One app to order ahead, pay, and collect stars. At the end of 2023: <b>34.3 million</b> active Rewards members in the U.S., "
     "about <b>59%</b> of sales in its U.S. company-operated stores.",
     "Ordering, paying, and rewards joined in one app (Rules 1 and 2)."),
    ("GOOD POINT 3", "Steady money every month", "good", "apple",
     "Apple's services earned <b>$96.2 billion</b> in fiscal 2024, with a gross margin of about 74%, from customers "
     "who already own an Apple device.",
     "Services on top of products (Rule 2)."),
    ("BAD POINT 1", "A trap turns customers into enemies", "bad", "hp",
     "HP printers blocked other companies' ink. Customers felt tricked, and HP paid a $1.5 million settlement.",
     "Rule 3 was broken (see Your call 3)."),
    ("BAD POINT 2", "Making leaving hard brings regulators", "bad", "amazon",
     "The FTC said Amazon signed up customers without clear agreement and made cancelling Prime very hard. "
     "In September 2025, Amazon agreed to pay <b>$2.5 billion</b> ($1 billion penalty, $1.5 billion back to customers) "
     "and to make cancelling as easy as joining.",
     "Rule 3 was broken."),
    ("BAD POINT 3", "Unfair rules for partners bring fines", "bad", "eu",
     "More than <b>&euro;1.8 billion</b> in Europe for Apple's rule that stopped music apps from telling users about cheaper prices.",
     "Rule 4 was broken (see Your call 4)."),
]
for label, head, kind, lg, story, why in PC:
    slide(f"GOOD AND BAD POINTS / {label}", f"{label.capitalize()}: {head}",
          '<div style="display:flex;gap:.45in;align-items:flex-start;">' + logo(lg, 2.0)
          + '<div style="flex:1;">' + card("What happened", f'<p style="font-size:30px">{story}</p>', "card")
          + card("The lesson", f'<p style="font-size:30px">{why}</p>', f"card {kind}\" style=\"margin-top:.2in") + "</div></div>",
          f"SESSION {SESSION} / {label}")
    if label == "BAD POINT 2":
        slide("GOOD AND BAD POINTS / BAD POINT 2 / TIMELINE", "Amazon Prime: what happened, step by step",
              fig("tl_amazon", 5.6), f"SESSION {SESSION} / BAD POINT 2 TIMELINE")

slide("GOOD AND BAD POINTS / THE MAP", "Value or trap: the map",
      fig("value_trap", 6.3), f"SESSION {SESSION} / VALUE OR TRAP")

discussion(3, 6, "Discussion 3: One Tunghai app, good and bad points",
           "Decide what would make students stay with one Tunghai app <b>by choice</b>, and what would make them feel "
           "<b>trapped or angry</b>. You will use these answers in Exercise 3.",
           "one good point and one bad point of your own",
           ["GOOD OR BAD POINT", "A SIMILAR COMPANY", "THE RULE THAT HELPS OR PROTECTS"],
           ["<i>Bad point: students who do not use the app pay double late fines, so they feel trapped.</i>",
            "<i>Amazon Prime: hard to leave, and the FTC stepped in.</i>",
            "<i>Rule 3: the same fines for everyone; win students with reminders.</i>"],
           [38, 28, 34], where="<b>My good point</b> and <b>My bad point</b> rows")

# ---------- Tools ----------
TOOLS = [
    ("Tool 1", "Better-together check (Rule 1)",
     "For two of your own products or parts, finish the sentence <b>\"When I use [part A] with [part B], I get ...\"</b> "
     "If you cannot finish it, the two parts only share a logo.",
     "\"When I use iLearn with the library, I get my reading list with the shelf status in one tap.\" <b>Strong.</b><br>"
     "\"When I use the library news page with lunch orders, I get ...\" If you cannot say what: <b>weak</b>."),
    ("Tool 2", "Come-back check (Rule 2)",
     "Which service would customers use <b>every week</b>, and why? A service used once does not bring customers back.",
     "Due-date reminders: every time students borrow. Lunch orders: every day. A library news page: opened once."),
    ("Tool 3", "Leave test (Rules 3 and 4)",
     "If a customer wanted to leave tomorrow, what would they lose? For each loss: a <b>benefit</b> they would miss (value) "
     "or a <b>punishment</b> for leaving (trap)? Then: are our rules fair to partners?",
     "A student who leaves loses one-tap renewals and reading lists: <b>value</b>. A student pays double late fines "
     "for not using the app: <b>trap</b>."),
    ("Tool 4", "Trade-off and decision rule (from Session 2.1)",
     "<b>Trade-off:</b> what you give up to get something you value more. <b>Decision rule:</b> a number, a time, "
     "and an action that would change your decision.",
     "We give up forcing students (some keep using the website) to keep their trust. \"If fewer than 1,000 students open "
     "the app every week by the end of the term, we will ask 100 students which part to fix first.\""),
]
for i, (no, name, q, ex) in enumerate(TOOLS, 1):
    slide(f"BEFORE THE EXERCISES / {no.upper()}", f"{no}: {name}",
          two(flexcard("The question to ask", f"<p>{q}</p>", "card", "THINKING TOOL"),
              flexcard("Example: the Tunghai app", f"<p>{ex}</p>", "card good", "WHAT IT LOOKS LIKE")),
          f"SESSION {SESSION} / TOOL {i} OF 4")

# ---------- Exercise 1 ----------
slide("EXERCISE 1 / EASY / 10 MIN / WORKSHEET PART 7", "Value or trap?",
      task("For each move, write <b>why customers stay</b>. Then decide: lock-in by <b>value</b> or by <b>trap</b>? (Tool 3)")
      + table(["MOVE", "WHY DO CUSTOMERS STAY?", "VALUE OR TRAP?"],
              [["<i>Example: a music app lets users export their playlists to other apps</i>",
                "<i>Leaving is easy, so the users who stay do so for the app itself</i>", "<i>Value</i>"],
               ["(a) Photos taken on a company's phone appear on the same company's laptop automatically", "", ""],
               ["(b) A gym charges $200 to cancel a membership", "", ""],
               ["(c) A coffee app gives stars that customers trade for free drinks", "", ""],
               ["(d) A cloud storage company hides the \"delete account\" button behind 12 steps", "", ""]],
              [48, 36, 16], fs=26),
      "EXERCISE 1 / WORKSHEET")

# ---------- Exercise 2 ----------
LI = '<li style="font-size:27px;line-height:1.25;margin-top:.07in;">'
slide("EXERCISE 2 / MEDIUM / 20 MIN / WORKSHEET PART 8", "Fix GymPal's lock-in plan",
      task("For each of the six plan points: good or bad? Which rule? Fix every bad point in one sentence. "
           "Then warn the CEO about the most dangerous point.")
      + two(flexcard("GymPal (imagined company)", ul(["Five gyms near universities, with one GymPal app.",
                                   "Many students join in <b>September</b> but stop coming by <b>December</b>.",
                                   "CEO <b>Jason Miller</b> wants members to stay."]), "card", "SCENARIO"),
            flexcard("Jason's plan", '<ol style="margin:0;padding-left:.35in;">'
                     + LI + "One app books classes, opens the door, and records workouts from GymPal's machines.</li>"
                     + LI + "To cancel: come to the front desk in person and fill in a paper form.</li>"
                     + LI + "A $3-a-month plan with training videos chosen from your own workout records.</li>"
                     + LI + "Members cannot download their workout history or move it to another app.</li>"
                     + LI + "Smoothie shops in the gyms pay GymPal 40% of each sale and may not mention their cheaper app.</li>"
                     + LI + "Other workout apps can read a member's records, with permission, for a small, clear fee.</li></ol>",
                     "card", "SIX POINTS")),
      "EXERCISE 2 / SCENARIO")

slide("EXERCISE 2 / STEP 2", "Warn the CEO",
      task("Copy the template and replace every [bracket]. The example uses a different business.")
      + two(tbox("TEMPLATE", "The most dangerous point is [number], because [what could happen to members or partners].\n"
                             "It breaks [rule], so we should [your fix]."),
            tbox("WORKED EXAMPLE: A MUSIC APP",
                 "The most dangerous point is locked playlists, because users would feel trapped and new users would "
                 "choose another app. It breaks Rule 3, so we should let users export their playlists.")),
      "EXERCISE 2 / TEMPLATE AND WORKED EXAMPLE")

# ---------- Exercise 3 ----------
slide("EXERCISE 3 / HARD / 30 MIN / WORKSHEET PART 9", "Grow the library app into one app for campus life",
      task("Turn an app with 1K+ downloads into one students open every week, <b>without a trap</b>. <b>Step 1:</b> fill in the plan. "
           "<b>Step 2:</b> write a 3-bullet memo to the university leaders in charge of the app. "
           "<b>Step 3:</b> present it in 2 minutes.")
      + table(["STEP 1: QUESTION", "USE"],
              [["1. Two Tunghai services that work better together in one app, and what students get", "Tool 1; your worksheet Part 3"],
               ["2. One service students would use every week, and why", "Tool 2"],
               ["3. The teammate's quick fix: value or trap, and what you will do instead", "Tool 3; your worksheet Part 6"],
               ["4. One fair rule for campus shops or clubs that join the app", "Tool 3"]], [66, 34], fs=28),
      "EXERCISE 3 / PLAN")

slide("EXERCISE 3 / STEP 2", "Write a 3-bullet memo (Tool 4)",
      '<div class="small-label">TEMPLATE</div>' + tmpl(
          "To: The university leaders in charge of the Tunghai app\n"
          "1. Decision and evidence: We should keep students by [two parts that work better together] because [the rule it follows] "
          "and [one problem from Discussion 1 that it solves].\n"
          "2. Biggest risk and trade-off: Students could feel trapped if [risk]. We give up [what we lose] to gain [what we win].\n"
          "3. Next step and decision rule: In the next three months we will [one action] and measure [one number]. "
          "We will change this decision if [result].")
      + '<div class="takeaway"><b>Step 3:</b> give a 2-minute presentation using your three bullets.</div>',
      "EXERCISE 3 / MEMO TEMPLATE")

slide("EXERCISE 3 / WORKED EXAMPLE", "GymPal: keep members with one app",
      tmpl("To: Jason Miller, CEO, GymPal\n"
           "1. Decision and evidence: We should keep members with one GymPal app that books classes, opens the door, and "
           "records workouts, because each part works better with GymPal's other parts (Rule 1): members said the old way "
           "took too many steps.\n"
           "2. Biggest risk and trade-off: Members could feel trapped if cancelling stays hard. We give up some members who "
           "leave easily to keep the trust of the members who stay.\n"
           "3. Next step and decision rule: In the next three months we will let members cancel in the app and measure how many "
           "September members still come in December. We will change the plan if fewer than half of them still come."),
      "EXERCISE 3 / WORKED EXAMPLE")

# ---------- Wrap-up ----------
slide("WRAP-UP / SUCCESS CHECK", "Can you do these three things?",
      '<div class="flow" style="grid-template-columns:repeat(3,1fr);">'
      '<div class="card"><div class="n">01</div><p>Find which of a company\'s own products are better together.</p></div>'
      '<div class="card"><div class="n">02</div><p>Tell lock-in by value from lock-in by trap with the leave test.</p></div>'
      '<div class="card"><div class="n">03</div><p>Compare the good and bad points of an ecosystem, and write a decision rule.</p></div></div>'
      + '<p style="font:700 34px/1.3 \'Times New Roman\';margin:.25in 0 0;border-left:8px solid #991b1b;padding-left:.2in;">'
      f"Key question: &ldquo;{KEYQ}&rdquo;</p>"
      '<div class="takeaway">Submit: on the web worksheet, click <b>Save as PDF</b>. File name format: '
      "<b>StudentID_FirstName_LockIn.pdf</b> (for example, s12345678_Kevin_LockIn.pdf). "
      "Upload the PDF to iLearn by the end of class.</div>",
      f"SESSION {SESSION} / WRAP-UP")

slide("REFERENCES", "Sources",
      "".join(f'<p class="ref" style="font-size:19px;margin-bottom:.05in;">{r}</p>' for r in [
          "Google Play. 東海大學圖書館 (Tunghai University Library app), Hyweb: 1K+ downloads, 3.2 stars (5 reviews), updated Nov 17, 2016. Checked Dec 15, 2026.",
          "Shapiro, C., &amp; Varian, H. R. (1999). Information Rules (Chapter 5, Recognizing lock-in). Harvard Business School Press.",
          "Apple Inc. Unlock your Mac with Apple Watch (macOS User Guide); Unlock your iPhone with Apple Watch when wearing a face mask (Apple Support).",
          "Apple Inc. (2024). Apple reports first quarter results (active devices); Apple reports fourth quarter results (fiscal 2024 services).",
          "Microsoft (2013, January 29). Microsoft releases Office 365 Home Premium. Microsoft (2025). Earnings release FY25 Q4 (Microsoft 365 Consumer subscribers).",
          "Starbucks Corporation (2024). Q1 fiscal 2024 earnings call (Starbucks Rewards members).",
          "Top Class Actions (2018, September 24). HP ink cartridge class action settles for $1.5M. The Register (2018, September 21).",
          "Engadget (2016, September 29). HP says it should've better explained blocking third-party ink.",
          "Federal Trade Commission (2025, September 25). FTC secures historic $2.5 billion settlement against Amazon.",
          "European Commission (2024, March 4). Commission fines Apple over &euro;1.8 billion over abusive App Store rules for music streaming providers.",
          "MacRumors (2018, December 28). Netflix no longer offering in-app subscriptions. TechCrunch (2022, July 25). Netflix's iOS sign-up button."]),
      f"SESSION {SESSION} / REFERENCES")

# ---------- Answer keys ----------
slide("ANSWER KEY", "Answers to the activities and exercises",
      '<p class="statement" style="font-weight:400;">Open these slides only after you finish. '
      "Compare your answers and reasons, and ask about any difference.</p>",
      f"SESSION {SESSION} / ANSWER KEY")

slide("ANSWER KEY / YOUR CALL AND EXERCISE 1", "Your call and Exercise 1",
      '<div class="card good">' + ul([
          "<b>Your call:</b> Apple (the watch) and Microsoft (Office) chose <b>B</b>, and both kept customers coming back. "
          "HP and Apple (music apps in Europe) chose <b>A</b> and were punished. Any choice is fine if your reason uses the rule.",
          "<b>(a) Value:</b> the company's phone and laptop work better together. <b>(b) Trap:</b> leaving is made expensive.",
          "<b>(c) Value:</b> customers earn a real reward. <b>(d) Trap:</b> leaving is made hard on purpose."]) + "</div>",
      "ANSWER KEY 1 OF 3")

slide("ANSWER KEY / EXERCISE 2", "GymPal: three good points, three bad",
      '<div class="card good">' + ul([
          "<b>1 Good, Rule 1:</b> each part works better with GymPal's other parts. "
          "<b>2 Bad, Rule 3:</b> let members cancel in the app, as easily as they joined (see Amazon Prime).",
          "<b>3 Good, Rule 2:</b> a service used every week, built on members' own data. "
          "<b>4 Bad, Rule 3:</b> let members download their history; keep them with better training.",
          "<b>5 Bad, Rule 4:</b> a small, clear fee, and let shops tell members about their app. "
          "<b>6 Good, Rule 4:</b> fair, clear access, with the member's permission.",
          "Most dangerous: usually <b>2</b> (members feel trapped, and regulators may step in), though 4 or 5 can be argued well."]) + "</div>",
      "ANSWER KEY 2 OF 3")

slide("ANSWER KEY / EXERCISE 3", "What a strong Tunghai app plan looks like",
      '<div class="card good">' + ul([
          "Joins two services students really use together, such as iLearn and the library (Rule 1).",
          "Adds a service used every week, such as due-date reminders, seat booking, or lunch orders (Rule 2).",
          "Calls the teammate's quick fix a trap; keeps the website, the plastic card, the same fines for everyone, and record downloads (Rule 3); "
          "gives every campus shop the same small, clear fee (Rule 4).",
          'Decision rule: "If fewer than 1,000 students open the app every week by the end of the term, '
          'we will ask 100 students which part to fix first."']) + "</div>",
      "ANSWER KEY 3 OF 3")


def slide_refs():
    """Slides each worksheet part should look at (read by build_session_5_2_worksheet_web.py)."""
    def nums(pred):
        return [i for i, sl in enumerate(slides, 1) if pred(sl[0], sl[1])]

    def span(xs):
        return f"{xs[0]}" if len(xs) == 1 else f"{xs[0]}–{xs[-1]}"

    def pages(xs):
        return ("slide " if len(xs) == 1 else "slides ") + span(xs)
    part = {n: nums(lambda e, t, n=n: f"WORKSHEET PART {n}" in e) for n in range(1, 10)}
    problem = nums(lambda e, t: e.startswith("THE PROBLEM"))
    ecos = nums(lambda e, t: e.startswith("BIG COMPANIES"))
    rules = nums(lambda e, t: e.startswith("THE FOUR RULES / RULE") and "TIMELINE" not in e)
    goodbad = nums(lambda e, t: e.startswith("GOOD AND BAD POINTS"))
    tools = nums(lambda e, t: e.startswith("BEFORE THE EXERCISES"))
    ex2 = nums(lambda e, t: e.startswith("EXERCISE 2"))
    ex3 = nums(lambda e, t: e.startswith("EXERCISE 3"))
    return {
        "1": f"{pages(part[1])} (warm-up)",
        "2": f"{pages(problem + part[2])} (the problem and Discussion 1)",
        "3": f"{pages(part[3])} (Discussion 2)",
        "4": f"{pages(ecos + part[4])} (big companies' ecosystems and the activity)",
        "5": f"slides {', '.join(map(str, part[5]))} (one choice before each rule)",
        "6": f"{pages(goodbad)} (good and bad points, and the map) and {pages(part[6])} (Discussion 3)",
        "7": f"{pages(part[7])} (the moves) and slide {tools[2]} (Tool 3)",
        "8": f"{pages(ex2)} (GymPal's plan and the template) and slides {', '.join(map(str, rules))} (the four rules)",
        "9": f"{pages(ex3)} (task, memo template, worked example) and {pages(tools)} (the four tools)",
    }


if __name__ == "__main__":
    Path(__file__).resolve().parent.parent.joinpath("slides", "session_5_2_refs.json").write_text(
        json.dumps(slide_refs(), indent=1, ensure_ascii=False), encoding="utf-8")
    build(slides, SESSION, TITLE)
