"""Build the Session 3.4 lecture deck (HTML + PDF) for course 1170.

Usage: python3 scripts/build_session_3_4_deck.py
Reuses the Session 2.1 deck style and the Session 2.2 slide helpers.
Order follows 1170.md: problem -> Discussions 1-2 -> concept -> big companies -> rules (Your call)
-> good and bad points -> Discussion 3 -> tools -> exercises. Answer keys go to the end.
"""
from pathlib import Path
import json
import re
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_session_2_1_deck import card, ul, tmpl  # noqa: E402
from build_session_2_2_deck import two, flexcard, tbox, term, build  # noqa: E402

SESSION = "3.4"
TITLE = "The Open Ecosystem Strategy"
slides = []


def slide(eyebrow, title, body, footer):
    # no section numbers in the eyebrow: only worksheet PART numbers are shown to students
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


def discussion(no, part, title, why, mine, header, example, widths, where="<b>My ideas</b>"):
    slide(f"DISCUSSION {no} / PAIRS / 10 MIN / WORKSHEET PART {part}", title,
          two(flexcard("Why we discuss this", f"<p>{why}</p>", "card", "PURPOSE"),
              flexcard("Steps", ul([f"<b>Alone, 3 min:</b> write {mine} in {where}.",
                                    "<b>Pair, 5 min:</b> share. Add your partner's different ideas in <b>From my partner</b>.",
                                    "<b>Class, 2 min:</b> some students present."]),
                       "card", "HOW"))
          + '<div class="small-label" style="margin-top:.22in;">WHAT YOU WRITE (EXAMPLE ROW)</div>'
          + table(header, [example], widths, fs=24 if len(header) > 3 else 27),
          f"SESSION {SESSION} / DISCUSSION {no}")


NEWS = {
    "Rule 4": ("news_amazon_cnbc_2022.png", "Amazon and the EU, December 2022",
               "CNBC, 20 December 2022: Amazon reaches a settlement with the European Union."),
    "BAD POINT 1": ("news_facebook_guardian_2018.png", "Facebook and Cambridge Analytica, March 2018",
                    "The Guardian, 17 March 2018: the news that started the case."),
    "BAD POINT 3": ("news_unity_axios_2023.png", "Unity's new fee, September 2023",
                    "Axios, 22 September 2023: after angry reactions, Unity apologizes and changes its plan."),
}


def news(key, footer):
    img, title, cap = NEWS[key]
    slide("IN THE NEWS", title,
          f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;min-height:0;">'
          f'<img src="../assets/images/{img}" alt="{title}: news screenshot" '
          'style="max-width:100%;max-height:5.6in;object-fit:contain;border:1.2px solid #aeb7c1;background:#fff;">'
          f'<p class="ref" style="margin-top:.16in;font-size:24px;">{cap}</p></div>',
          footer)


# ---------- Cover and how we work ----------
slide(f"MODULE 3 / COMPETITIVE STRATEGY &amp; INNOVATION FRAMEWORKS / SESSION {SESSION}", "",
      f'<div style="margin-top:1.1in;"><p style="margin:0;font:700 96px/1.05 \'Times New Roman\';color:#172033;">{TITLE}</p>'
      '<p style="margin:.35in 0 0;font:400 46px/1.3 \'Times New Roman\';color:#354052;">'
      "Can one university teach every course its students want?</p></div>",
      "COURSE 1170 / DIGITAL TRANSFORMATION &amp; PLATFORM STRATEGY")

slide("HOW WE WORK TODAY", "Discuss in pairs, write on your worksheet",
      ul(["<b>Download:</b> get the worksheet from the course page (Session 3.4, <b>Download Worksheet</b>) and open it in Word.",
          "<b>Discussions:</b> talk with the classmate next to you (pairs).",
          "<b>Worksheet:</b> in each discussion, first write your own ideas, then add your partner's different ideas. "
          "Write the results of every discussion and exercise on it.",
          "<b>Presenting:</b> the teacher asks some students to present from their own worksheet, so finish every part."]).replace("<ul>", '<ul style="font-size:36px;line-height:1.5;">'),
      f"SESSION {SESSION} / CLASS RULES")

# ---------- 1. Problem, Discussions 1 and 2 ----------
def side(who, qs):
    return (f'<div class="card" style="padding:.14in .2in;"><h3 style="font-size:30px;margin:0 0 .06in;">{who}</h3>'
            f'<p style="font-size:25px;line-height:1.3;">{qs}</p></div>')


BG = ('<img src="../assets/images/photo_tunghai_chapel_bg.jpg" alt="" '
      'style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.16;z-index:0;">')

slide("1. THE PROBLEM", "At Tunghai, almost everything is made inside",
      BG + '<div style="position:relative;z-index:1;"><div style="display:flex;gap:.35in;align-items:flex-start;">'
      '<div style="flex:0 0 5.6in;">'
      + card("How Tunghai works today", ul([
          "Tunghai decides <b>which courses</b> open.",
          "Tunghai's <b>own teachers</b> teach them.",
          "Tunghai sets the <b>times</b> and <b>class sizes</b>.",
          "Tunghai decides <b>when to add</b> a new topic."]), "card", "A CLOSED SYSTEM")
      + "</div>"
      '<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;gap:.16in;">'
      + side("Choice", "Can you find the courses you want?")
      + side("Time", "Do classes fit your timetable? Are they full?")
      + side("New topics", "How fast do new fields, such as AI, become courses?")
      + side("Your future", "Do you learn the skills that jobs need?")
      + "</div></div>"
      '<div class="takeaway" style="background:rgba(248,245,239,.85);">As a student, what problems does this closed system cause you? Think about each side.</div></div>',
      f"SESSION {SESSION} / THE PROBLEM")

discussion(1, 1, "Discussion 1: What is the problem?",
           "Find the problems this closed system causes <b>for you as a student</b>: choice, time, new topics, and your future. "
           "You will solve these problems in Discussion 2.",
           "your own two problems",
           ["PROBLEM", "WHO HAS THIS PROBLEM?", "WHY CAN'T THE SCHOOL FIX IT ALONE?"],
           ["<i>There is no AI course</i>", "<i>Students who want to work at AI companies</i>",
            "<i>Not enough teachers who can teach AI</i>"], [30, 33, 37])

discussion(2, 2, "Discussion 2: How can we fix these problems?",
           "Find a fix for your problems from Discussion 1. Tunghai cannot hire many more teachers: "
           "<b>who outside Tunghai could help?</b>",
           "a fix for each of your two problems",
           ["MY PROBLEM (DISCUSSION 1)", "MY FIX", "WHO OUTSIDE TUNGHAI COULD HELP?", "WHAT MUST TUNGHAI KEEP OR CHECK?"],
           ["<i>There is no AI course</i>", "<i>Count an online AI course for credit</i>", "<i>An online course company</i>",
            "<i>Check the course quality first; Tunghai still gives the degree</i>"], [22, 26, 22, 30])

def photo(name, credit, h=4.2, w=None):
    ws = f"width:{w}in;" if w else ""
    return (f'<div style="flex:none;"><img src="../assets/images/{name}" alt="campus photo" '
            f'style="height:{h}in;{ws}object-fit:cover;border:1.2px solid #aeb7c1;display:block;">'
            f'<p style="margin:.05in 0 0;font:400 15px \'Times New Roman\';color:#6b7280;">Photo: {credit}, via Wikimedia Commons</p></div>')


def case(logos, name, text, lh=.85):
    return ('<div class="card" style="display:flex;gap:.25in;align-items:center;padding:.14in .2in;">'
            + '<div style="display:flex;gap:.1in;flex:none;">' + "".join(logo(x, lh) for x in logos) + "</div>"
            + f'<div><p style="font-size:27px;margin:0;"><b>{name}</b></p><p style="font-size:25px;margin:.04in 0 0;">{text}</p></div></div>')


slide("3. REAL UNIVERSITIES ALREADY DO THIS / 1 OF 3", "Near us: universities in Taiwan",
      '<div style="display:flex;gap:.35in;align-items:flex-start;">'
      + photo("photo_ntu_palm.jpg", "Daderot, CC0", h=5.4, w=4.6)
      + '<div style="flex:1;display:flex;flex-direction:column;gap:.18in;">'
      + case(["ntu", "ntnu", "ntust"], "NTU System",
             "Students take courses at the other two schools: up to 1/3 of their credits each term.", lh=1.05)
      + case([], "Taiwan National University System",
             "11 national universities, such as NCHU. About 10,000 courses are open to all; 2 courses are free.")
      + case(["tunghai"], "Tunghai",
             "Tunghai leads the Central Taiwan AI Resource Center: 15 schools share AI courses.", lh=1.6)
      + "</div></div>",
      f"SESSION {SESSION} / REAL CASES: TAIWAN")

slide("3. REAL UNIVERSITIES ALREADY DO THIS / 2 OF 3", "Other countries: the USA and Europe",
      two('<div style="flex:1;">' + photo("photo_fivecollege.jpg", "Jodamaster, CC BY-SA 4.0", h=3.6, w=6.6)
          + card("Five College Consortium (USA)", '<p style="font-size:26px">Students of 5 colleges choose from about '
                 "<b>7,000</b> courses, with no extra fee.</p>", "card\" style=\"margin-top:.15in") + "</div>",
          '<div style="flex:1;">' + '<div style="height:3.6in;display:flex;align-items:center;justify-content:center;">'
          + logo("eu", 3.2) + "</div><p style=\"margin:.05in 0 0;font:400 15px 'Times New Roman';color:#6b7280;\">&nbsp;</p>"
          + card("European Universities (EU)", '<p style="font-size:26px"><b>64+</b> alliances of <b>560+</b> universities: '
                 "students study at partner universities in other countries.</p>", "card\" style=\"margin-top:.15in") + "</div>"),
      f"SESSION {SESSION} / REAL CASES: USA AND EUROPE")

slide("3. REAL UNIVERSITIES ALREADY DO THIS / 3 OF 3", "Open to a company: Outlier.org and the University of Pittsburgh",
      '<div style="display:flex;gap:.4in;align-items:flex-start;">'
      + photo("photo_pitt_cathedral.jpg", "Crazypaco, CC BY 2.5", h=4.7, w=3.6)
      + '<div style="flex:1;">' + logo("pitt", 1.9)
      + card("How it works", ul(["<b>Outlier.org</b>, a company, makes online courses.",
                                 "The <b>University of Pittsburgh</b> gives 3 credits and an official transcript.",
                                 "This is the closest real case to your Discussion 2 example: an online course for credit."]),
             "card")
      + "</div></div>"
      + '<div class="takeaway" style="margin-top:.14in;font-size:28px;">The more a university opens, the more choice students get, '
      "and the more it must check (Rule 3).</div>",
      f"SESSION {SESSION} / REAL CASES: OPEN TO A COMPANY")

# ---------- 4. Concept ----------
slide("4. YOU JUST DESIGNED AN OPEN ECOSYSTEM", "Your Discussion 2 table already uses the words",
      table(["IN YOUR TABLE", "THE STRATEGY WORD", "OPEN TUNGHAI"],
            [["Who outside Tunghai could help?", "<b>Partner</b>", "Other universities, online course companies, company experts"],
             ["What must Tunghai keep or check?", "<b>Core</b>", "The degree, the review of every course, students' records"],
             ["Tunghai itself", "<b>Platform</b>", "Lets partners offer courses and sets the rules"]], [30, 22, 48], fs=30)
      + '<div class="takeaway">More choice for students, new courses faster, and at a lower cost: '
      "these are the benefits of an open ecosystem.</div>",
      f"SESSION {SESSION} / FROM YOUR IDEAS TO THE STRATEGY")

slide("4. THE STRATEGY IN ONE PARAGRAPH", f"What is the {TITLE[4:]}?",
      '<p class="para">A company opens its product so that outside companies or people, called <b>partners</b>, can build on it. '
      "The company becomes a <b>platform</b>: it <b>keeps the core</b> and <b>sets the rules</b>, and many partners add products, "
      "content, or ideas it could never build alone. Customers get more choice, partners get customers, and the platform becomes harder to leave.</p>"
      '<div class="takeaway">Use it when customers want more than your team can build, outside people can build it, '
      "and you can protect the core and the customers.</div>",
      f"SESSION {SESSION} / STRATEGY OVERVIEW")

slide("4. WORDS YOU NEED FIRST", "Platform, partner, ecosystem",
      term("Platform", "A company that lets others build on its product and sets the rules.",
           "an Open Tunghai where other schools and companies offer courses.")
      + term("Partner", "An outside company or person that builds something on the platform.",
             "an online course company that offers an AI course for Tunghai credit.")
      + term("Ecosystem", "The platform plus all its partners and users, who help each other.",
             "Tunghai, its partner course providers, and its students."),
      f"SESSION {SESSION} / KEY TERMS 1 OF 2")

slide("4. WORDS YOU NEED FIRST", "Core, revenue share, API",
      term("Core", "The central parts the platform keeps, because they hold its value and users' trust.",
           "Tunghai keeps the degree, course review, and students' records.")
      + term("Revenue share", "How the money from a partner's sales is split with the platform.",
             "a $100 course fee: the partner gets $70, Tunghai keeps $30.")
      + term("API", "Rules that let one program safely use parts of another program.",
             "a partner's online course sends grades straight into Tunghai's records."),
      f"SESSION {SESSION} / KEY TERMS 2 OF 2")

# ---------- 5. Big companies ----------
MAP = [("android", "Google (Android)", "Phone makers such as Samsung, Xiaomi, OPPO make Android phones", "Search, Play Store, Google apps"),
       ("airbnb", "Airbnb", "Hosts list their own rooms and homes", "The app, payments, reviews"),
       ("amazon", "Amazon Marketplace", "Outside sellers sell about 60% of all items sold (early 2026)", "Website, customers, payments, delivery"),
       ("youtube", "YouTube", "Creators upload videos and share the ad money", "Player, ads system, viewers' data"),
       ("line", "LINE", "Students and artists draw and sell stickers", "Chat app, accounts, payments")]
slide("5. BIG COMPANIES USE OPEN ECOSYSTEMS", "Each one opens a different part, and keeps a different core",
      '<table style="table-layout:fixed;"><colgroup><col style="width:9%"><col style="width:19%"><col style="width:42%"><col style="width:30%"></colgroup>'
      "<tr><th></th><th>COMPANY</th><th>WHAT PARTNERS DO</th><th>WHAT IT KEEPS (CORE)</th></tr>"
      + "".join(f'<tr><td style="padding:.03in;">{logo(k, .7)}</td><td style="font-size:26px;"><b>{n}</b></td>'
                f'<td style="font-size:25px;">{d}</td><td style="font-size:25px;">{c}</td></tr>' for k, n, d, c in MAP)
      + "</table>",
      f"SESSION {SESSION} / REAL COMPANIES")

slide("5. ACTIVITY / ALONE / 2 MIN / WORKSHEET PART 3", "Find it on your phone",
      '<p class="statement">Find one thing on your phone that the company did <u>not</u> make itself.</p>'
      '<div style="display:flex;gap:.5in;margin:.1in 0 .3in;">' + logo("youtube", 1.3) + logo("googleplay", 1.3) + logo("line", 1.3) + "</div>"
      + ul(["A YouTube video made by a creator", "An app made by a small company", "A LINE sticker set drawn by a student or artist"]).replace(
          "<ul>", '<ul style="font-size:34px;line-height:1.5;">')
      + '<div class="takeaway">Write: what it is / which company\'s platform it is on / who made it.</div>',
      f"SESSION {SESSION} / PHONE ACTIVITY")

# ---------- 6. Rules with Your call ----------
RULES = [
    ("Rule 1", "Open the edges, keep the core", "airbnb", "Airbnb",
     "Guests and hosts are strangers. How should the guest pay?",
     "Guests pay hosts directly.", "Guests pay Airbnb; Airbnb pays the host after the guest checks in.",
     "Airbnb chose <b>B</b>. Guests pay through Airbnb, and Airbnb usually sends the money to the host about 24 hours after check-in. "
     "Payments stay in Airbnb's core, so guests feel safe and hosts get paid.",
     "Let partners add features around your product, but keep the parts that hold your value and users' trust.",
     "Tunghai keeps the degree and students' records; partners only teach courses.",
     "Opening everything, including payments and users' data, with no control."),
    ("Rule 2", "Make it worth it for partners to join", "youtube", "YouTube, 2007",
     "People already upload videos for free. YouTube earns money from ads shown with them.",
     "Keep all the ad money: people upload anyway.", "Share the ad money with the people who make the videos.",
     "YouTube chose <b>B</b> (YouTube Partner Program, 2007). Today creators receive <b>55%</b> of the ad money from long videos. "
     "In 2024, YouTube said it had paid creators, artists, and media companies <b>$70 billion</b> in three years.",
     "Partners build only if they earn more than it costs them. Give them customers, tools, and a fair share.",
     "Partner teachers need students, an easy online classroom, and fair pay.",
     "Taking so much that partners cannot cover their costs. Nobody joins."),
    ("Rule 3", "Set clear rules and check quality", "googleplay", "Google Play",
     "Millions of new apps arrive every year.",
     "Put every app in the store at once: faster and cheaper.", "Review every app before users can download it.",
     "Google chose <b>B</b>. In 2023, Google stopped <b>2.28 million</b> apps that broke its rules from being published on Google Play.",
     "Users trust the platform, not each small partner. Check partners' work before it reaches users.",
     "A teacher committee reviews every partner course before it counts for credit.",
     "Letting anything in without checks. A few bad products hurt trust in the whole platform."),
    ("Rule 4", "Do not compete unfairly with your partners", "amazon", "Amazon",
     "Amazon sees which outside sellers' products sell best. Amazon also sells its own products.",
     "Use sellers' data to make cheaper copies of the best products.", "Do not use sellers' private data for Amazon's own products.",
     "In 2020, news reports said Amazon staff had used sellers' private data to plan Amazon's own products. "
     "The EU investigated, and in December 2022 Amazon made a <b>legally binding promise</b> to stop doing this in Europe.",
     "Partners invest because they trust you. Do not copy their products, change the rules suddenly, or push them out.",
     "If a partner's course becomes popular, Tunghai does not copy it with a cheaper version.",
     "Copying a partner's best product, or changing the rules suddenly (see Unity in the bad points)."),
]


def choice(letter, text):
    return (f'<div class="card" style="flex:1;"><div style="font:700 60px \'Times New Roman\';color:#991b1b;">{letter}</div>'
            f'<p style="font-size:34px;">{text}</p></div>')


for no, name, lg, comp, q, a, b, happened, rule, tunghai, mistake in RULES:
    slide(f"6. {no.upper()} / YOUR CALL / WORKSHEET PART 4", f"Your call: {comp}",
          '<div style="display:flex;gap:.4in;align-items:center;margin-bottom:.25in;">' + logo(lg, 1.3)
          + f'<p class="statement" style="margin:0;">{q}</p></div>'
          '<div style="display:flex;gap:.4in;">' + choice("A", a) + choice("B", b) + "</div>"
          + '<div class="takeaway">Raise your hand for A or B. Write your choice and one reason on your worksheet '
          "<b>before</b> the answer is shown.</div>",
          f"SESSION {SESSION} / {no.upper()} YOUR CALL")
    slide(f"6. THE FOUR RULES / {no.upper()}", f"{no}: {name}",
          f'<p class="statement" style="font-size:34px;margin-bottom:.18in;">{rule}</p>'
          + two(flexcard(f"What {comp.split(',')[0]} did", f'<p style="font-size:28px">{happened}</p>', "card good", "WHAT HAPPENED"),
                '<div style="flex:1;">'
                + card("For Open Tunghai", f'<p style="font-size:28px">{tunghai}</p>', "card", "APPLY IT")
                + card("Common mistake", f'<p style="font-size:28px">{mistake}</p>', "card bad\" style=\"margin-top:.18in", "AVOID")
                + "</div>"),
          f"SESSION {SESSION} / {no.upper()} OF 4")
    if no in NEWS:
        news(no, f"SESSION {SESSION} / {no.upper()} IN THE NEWS")

# ---------- 7. Good points and bad points ----------
PC = [
    ("GOOD POINT 1", "More choice for users", "good", ["android"],
     "Many companies make Android phones, so people can find a phone at almost every price, from cheap to expensive.",
     "Google opened the operating system and kept its core (Rule 1)."),
    ("GOOD POINT 2", "New products come faster and at a lower cost", "good", ["line", "lego"],
     "<b>LINE:</b> from 2014, anyone could sell stickers. In the first year, 390,000+ creators from 156 countries joined; "
     "their stickers sold about 8.9 billion yen ($75 million).<br><b>LEGO Ideas:</b> a fan design with 10,000 supporters "
     "is reviewed by LEGO; if made, the fan gets 1% of sales.",
     "Fair rewards and a review of every idea (Rules 2 and 3)."),
    ("GOOD POINT 3", "Users stay, because new content keeps coming", "good", ["youtube", "minecraft"],
     "<b>YouTube:</b> creators upload new videos every day, so viewers keep coming back.<br>"
     "<b>Minecraft Marketplace:</b> since 2017, approved creators sell maps and skins in the game; by 2021 they had earned "
     "more than $350 million.",
     "Creators earn, and only approved creators can sell (Rules 2 and 3)."),
    ("BAD POINT 1", "Quality and safety risks", "bad", ["facebook"],
     "In 2014, a quiz app on Facebook collected data from its users and their friends, up to 87 million people, "
     "and passed it to a political consulting company. In 2019, the U.S. FTC fined Facebook $5 billion.",
     "Facebook opened too much users' data and checked too little (Rules 1 and 3 broken)."),
    ("BAD POINT 2", "Less money from each sale, because it is shared", "bad", ["line"],
     "A $2 sticker set: the app store takes $0.60. If LINE draws the set itself, it keeps <b>$1.40</b>; "
     "if a creator draws it, LINE keeps about half, <b>$0.70</b>.",
     "LINE earns less per set, but sells many more sets."),
    ("BAD POINT 3", "Partners can turn against you", "bad", ["unity"],
     "Game studios make games such as Pok&eacute;mon GO with Unity. In September 2023, Unity suddenly announced a fee for every "
     "game install, even for games already on sale. Developers were angry; Unity apologized within ten days, its CEO left, "
     "and it canceled the fee in 2024.",
     "Unity changed the rules suddenly (Rule 4 broken)."),
]
for label, head, kind, logos, story, why in PC:
    slide(f"7. GOOD AND BAD POINTS / {label}", f"{label.capitalize()}: {head}",
          '<div style="display:flex;gap:.45in;align-items:flex-start;">'
          + '<div style="display:flex;flex-direction:column;gap:.3in;">' + "".join(logo(x, 2.0) for x in logos) + "</div>"
          + '<div style="flex:1;">' + card("What happened", f'<p style="font-size:30px">{story}</p>', "card")
          + card("The lesson", f'<p style="font-size:30px">{why}</p>', f"card {kind}\" style=\"margin-top:.2in") + "</div></div>",
          f"SESSION {SESSION} / {label}")
    if label in NEWS:
        news(label, f"SESSION {SESSION} / {label} IN THE NEWS")

discussion(3, 5, "Discussion 3: Open Tunghai, good and bad points",
           "Decide what would get better and what could go wrong if Tunghai opened like a platform. "
           "You will use these answers in Exercise 3.",
           "one good point and one bad point of your own",
           ["GOOD OR BAD POINT?", "WHAT WOULD HAPPEN?", "A SIMILAR COMPANY", "IF BAD: WHICH RULE STOPS IT?"],
           ["<i>Bad point</i>", "<i>Some online courses could be poor</i>", "<i>Facebook: weak checks</i>",
            "<i>Rule 3: check every course before giving credit</i>"], [16, 28, 26, 30], where="<b>My good point</b> and <b>My bad point</b>")

# ---------- 9. Tools ----------
TOOLS = [
    ("Tool 1", "Open or keep (Rule 1)",
     "For each part of the product: does it hold our value or our users' trust? <b>Yes = keep</b> (core). <b>No = open</b> to partners.",
     "<b>Open:</b> teaching extra courses (AI, game design, languages).<br><b>Keep:</b> the degree, course review, grades and records."),
    ("Tool 2", "Partner deal check (Rule 2)",
     "A partner joins only if it can say yes to all three: <b>Customers</b> (many buyers?), <b>Tools</b> (easy to start?), "
     "<b>Money</b> (earn more than my costs?).",
     "Customers: thousands of students. Tools: Tunghai's online classroom. Money: a fair share of each course fee."),
    ("Tool 3", "Risk check (Rule 3)",
     "What is the worst thing a partner could do to our users? For each risk, write one check that stops it.",
     "Risk: an easy course gives credit without real learning. Check: a teacher committee reviews every course plan, and students rate every course."),
    ("Tool 4", "Trade-off and decision rule (from Session 2.1)",
     "<b>Trade-off:</b> what you give up to get something you value more. <b>Decision rule:</b> a number, a time, and an action that would change your decision.",
     "Tunghai gives up some control and shares course fees to offer many more courses quickly. "
     "\"If a partner course is rated below 3 out of 5 for two terms, we will stop offering it.\""),
]
for i, (no, name, q, ex) in enumerate(TOOLS, 1):
    slide(f"9. BEFORE THE EXERCISES / {no.upper()}", f"{no}: {name}",
          two(flexcard("The question to ask", f"<p>{q}</p>", "card", "THINKING TOOL"),
              flexcard("Example: Open Tunghai", f"<p>{ex}</p>", "card good", "WHAT IT LOOKS LIKE")),
          f"SESSION {SESSION} / TOOL {i} OF 4")

# ---------- Exercise 1 ----------
slide("EXERCISE 1 / EASY / 10 MIN / WORKSHEET PART 6", "Open ecosystem or not?",
      task("For each move, ask: <b>Does someone outside the company add something?</b> <b>What does the company keep?</b> "
           "Someone outside adds something + the company keeps the core = open ecosystem.")
      + table(["MOVE", "WHO OUTSIDE ADDS?", "WHAT THE COMPANY KEEPS", "OPEN OR NOT?", "RULE"],
              [["<i>Example: an e-book store lets small publishers sell their own books</i>", "<i>Small publishers</i>",
                "<i>Payments, price rules, reading app</i>", "<i>Open</i>", "<i>Rule 1</i>"],
               ["(a) A food delivery app lets local restaurants list menus and keeps a share of each order", "", "", "", ""],
               ["(b) A bubble tea shop hires one more staff member", "", "", "", ""],
               ["(c) A music app lets independent musicians upload songs and pays them per play", "", "", "", ""],
               ["(d) A phone maker makes its phones work only with its own chargers", "", "", "", ""]],
              [40, 16, 20, 12, 12], fs=25),
      "EXERCISE 1 / WORKSHEET")

# ---------- Exercise 2 ----------
slide("EXERCISE 2 / MEDIUM / 25 MIN / WORKSHEET PART 7", "Fix FilterLab's plan",
      task("For each of the six plan points: good or bad? Which rule? Fix every bad point in one sentence. "
           "Then warn the CEO about the most dangerous point.")
      + two(flexcard("FilterLab", ul(["A photo app with <b>5 million</b> users.",
                                       "Until now, its own team made all the filters.",
                                       "CEO <b>Ryan Brooks</b> plans a <b>Filter Store</b>: outside creators make and sell filters."]),
                     "card", "SCENARIO"),
            flexcard("Ryan's plan", '<ol style="margin:0;padding-left:.35in;font-size:24px;line-height:1.22;">'
                     "<li style=\"font-size:29px;line-height:1.25;margin-top:.07in;\">Creators see buyers' phone numbers and photos.</li>"
                     "<li style=\"font-size:29px;line-height:1.25;margin-top:.07in;\">FilterLab keeps 80% of every sale.</li>"
                     "<li style=\"font-size:29px;line-height:1.25;margin-top:.07in;\">New filters go on sale at once, with no review.</li>"
                     "<li style=\"font-size:29px;line-height:1.25;margin-top:.07in;\">Popular filters get a free FilterLab copy.</li>"
                     "<li style=\"font-size:29px;line-height:1.25;margin-top:.07in;\">Free filter-making tool; new creators on the home page for a week.</li>"
                     "<li style=\"font-size:29px;line-height:1.25;margin-top:.07in;\">Three months' notice before any rule change.</li></ol>", "card", "SIX POINTS")),
      "EXERCISE 2 / SCENARIO")

slide("EXERCISE 2 / STEP 2", "Warn the CEO",
      task("Copy the template and replace every [bracket]. The example uses a different platform.")
      + two(tbox("TEMPLATE", "The most dangerous point is [number], because [what could happen to users or creators].\n"
                             "It breaks [rule], so we should [your fix]."),
            tbox("WORKED EXAMPLE: A FOOD DELIVERY APP",
                 "The most dangerous point is the home addresses, because a restaurant worker could visit or bother "
                 "a customer later. It breaks Rule 1, so we should show the address only until the food is delivered.")),
      "EXERCISE 2 / TEMPLATE AND WORKED EXAMPLE")

# ---------- Exercise 3 ----------
slide("EXERCISE 3 / HARD / 50 MIN / WORKSHEET PART 8", "Open Tunghai: a proposal to the president",
      task("Write a proposal for an Open Tunghai where outside partners offer courses for credit. "
           "<b>Step 1:</b> fill in the plan. <b>Step 2:</b> write a 3-bullet memo. <b>Step 3:</b> present it in 2 minutes.")
      + table(["STEP 1: QUESTION", "USE"],
              [["1. What will Tunghai open? Who are the partners?", "Tool 1; your worksheet Part 2"],
               ["2. What will Tunghai keep?", "Tool 1"],
               ["3. Why will partners join? Customers, tools, money", "Tool 2"],
               ["4. What is the worst risk, and what check stops it?", "Tool 3; your worksheet Part 5"]], [70, 30], fs=29),
      "EXERCISE 3 / PLAN")

slide("EXERCISE 3 / STEP 2", "Write a 3-bullet memo to the president (Tool 4)",
      '<div class="small-label">TEMPLATE</div>' + tmpl(
          "To: The President, Tunghai University\n"
          "1. Decision and evidence: We should open [what] to [which partners] because [the rule it follows] "
          "and [one problem from Discussion 1 that it solves].\n"
          "2. Biggest risk and trade-off: The weakest point is [risk]. We give up [what we lose] to gain [what we protect or win].\n"
          "3. Next step and decision rule: In the next six months we will [one action] and measure [one number]. "
          "We will change this decision if [result].")
      + '<div class="takeaway"><b>Step 3:</b> give a 2-minute presentation using your three bullets.</div>',
      "EXERCISE 3 / MEMO TEMPLATE")

slide("EXERCISE 3 / WORKED EXAMPLE", "FilterLab: open the Filter Store?",
      tmpl("To: Ryan Brooks, CEO, FilterLab\n"
           "1. Decision and evidence: We should open the Filter Store to outside creators with a fair share and a review of every filter, "
           "because partners must earn more than they spend (Rule 2) and users must stay safe (Rule 3): our team makes only a few filters, "
           "but creators can make thousands.\n"
           "2. Biggest risk and trade-off: The weakest point is that a few creators may upload copied or harmful filters. "
           "We give up speed and pay for reviews to protect our users' trust.\n"
           "3. Next step and decision rule: In the next six months we will invite 200 creators and count how many filters pass review. "
           "We will change the plan if fewer than 50 creators have a filter on sale by then."),
      "EXERCISE 3 / WORKED EXAMPLE")

# ---------- Wrap-up ----------
slide("WRAP-UP / SUCCESS CHECK", "Can you do these three things?",
      '<div class="flow" style="grid-template-columns:repeat(3,1fr);">'
      '<div class="card"><div class="n">01</div><p>Explain an open ecosystem with the words platform, partner, core, revenue share, and API, and give a big-company example.</p></div>'
      '<div class="card"><div class="n">02</div><p>Design a deal that partners want to join and rules that protect users.</p></div>'
      '<div class="card"><div class="n">03</div><p>Compare the good and bad points of opening, and write a decision rule.</p></div></div>'
      '<div class="takeaway">Submit your worksheet: save it as PDF, name it StudentID_FirstName_Open.pdf '
      '(example: s1234567_Kevin_Open.pdf), and upload it to iLearn by the end of class.</div>',
      f"SESSION {SESSION} / WRAP-UP")

slide("REFERENCES", "Sources",
      "".join(f'<p class="ref" style="font-size:21px;margin-bottom:.07in;">{r}</p>' for r in [
          "Chesbrough, H. W. (2003). Open Innovation. Harvard Business School Press.",
          "Parker, G. G., Van Alstyne, M. W., &amp; Choudary, S. P. (2016). Platform Revolution. W. W. Norton.",
          "Airbnb Help Center. When you'll get your payout.",
          "YouTube Help. YouTube Partner Program overview: revenue share. Fortune (2024, February 6). YouTube CEO Neal Mohan's letter.",
          "Google Security Blog (2024, April). How we fought bad apps and bad actors in 2023.",
          "CNBC (2022, December 20). Amazon reaches settlement with EU on antitrust case. Marketplace Pulse (2026). Amazon is regaining 1P unit share.",
          "LINE Corporation (2015, May). LINE Creators Market first-year statistics. LEGO. What happens after 10,000 supporters?",
          "PC Gamer (2021). Minecraft modders have sold a billion mods for more than $350M.",
          "Federal Trade Commission (2019, July 24). FTC imposes $5 billion penalty on Facebook.",
          "Axios (2023, September 22). Unity apologizes. The Register (2024, September 12). Unity cancels runtime fees."]),
      f"SESSION {SESSION} / REFERENCES")

# ---------- Answer keys (moved to the end) ----------
slide("ANSWER KEY", "Answers to the activities and exercises",
      '<p class="statement" style="font-weight:400;">Open these slides only after you finish. '
      "Compare your answers and reasons, and ask about any difference.</p>",
      f"SESSION {SESSION} / ANSWER KEY")

slide("ANSWER KEY / YOUR CALL AND EXERCISE 1", "Your call and Exercise 1",
      '<div class="card good">' + ul([
          "<b>Your call:</b> Airbnb, YouTube, and Google chose <b>B</b> and grew. Amazon was accused of doing <b>A</b> and had to promise to stop in Europe.",
          "<b>(a)</b> Restaurants add menus; the app keeps payments, delivery rules, customer data: <b>open</b> (Rules 1, 2).",
          "<b>(b)</b> Nobody outside: <b>not open</b>. <b>(d)</b> Closed to outsiders: <b>not open</b>.",
          "<b>(c)</b> Musicians add songs; the app keeps the player, payments, rules: <b>open</b> (Rules 1, 2)."]) + "</div>",
      "ANSWER KEY 1 OF 3")

slide("ANSWER KEY / EXERCISE 2", "FilterLab: four bad points, two good",
      '<div class="card good">' + ul([
          "<b>1 Bad, Rule 1:</b> creators see only sales numbers. <b>2 Bad, Rule 2:</b> keep about half, or 0% of a new creator's first sales.",
          "<b>3 Bad, Rule 3:</b> review every filter; reject copied or harmful ones. <b>4 Bad, Rule 4:</b> never copy; promote the creator instead.",
          "<b>5 Good, Rule 2:</b> tools and customers. <b>6 Good, Rule 4:</b> no sudden changes.",
          "Most dangerous: usually <b>1</b> (users' private data and photos), though 3 or 4 can be argued well."]) + "</div>",
      "ANSWER KEY 2 OF 3")

slide("ANSWER KEY / EXERCISE 3", "What a strong Open Tunghai proposal looks like",
      '<div class="card good">' + ul([
          "Opens extra courses to other universities, online course companies, or company experts.",
          "Keeps the degree, course review, grades, and records (Rule 1); gives partners students, tools, and fair pay (Rule 2).",
          "Names a real risk, such as easy courses that give credit without learning, with a check: committee review and student ratings (Rule 3).",
          'Decision rule: "If a partner course is rated below 3 out of 5 for two terms, we will stop offering it."']) + "</div>",
      "ANSWER KEY 3 OF 3")



def slide_refs():
    """Slide numbers each worksheet part should look at (read by build_session_3_4_worksheet.py)."""
    def nums(pred):
        return [i for i, sl in enumerate(slides, 1) if pred(sl[0], sl[1])]

    def span(xs):
        return f"{xs[0]}" if len(xs) == 1 else f"{xs[0]}–{xs[-1]}"
    problem = nums(lambda e, t: e == "THE PROBLEM")
    d = {n: nums(lambda e, t, n=n: f"WORKSHEET PART {n}" in e) for n in range(1, 9)}
    rules = nums(lambda e, t: e.startswith("THE FOUR RULES / RULE"))
    calls = nums(lambda e, t: "YOUR CALL / WORKSHEET PART 4" in e)
    goodbad = nums(lambda e, t: e.startswith("GOOD AND BAD POINTS"))
    tools = nums(lambda e, t: e.startswith("BEFORE THE EXERCISES"))
    bigco = nums(lambda e, t: e.startswith("BIG COMPANIES"))
    ex2 = nums(lambda e, t: e.startswith("EXERCISE 2"))
    ex3 = nums(lambda e, t: e.startswith("EXERCISE 3"))
    def r(sl, ws=""):
        return {"slides": sl, "worksheet": ws}
    return {
        "1": r(f"{span(problem + d[1])} (the problem and Discussion 1)"),
        "2": r(f"{span(d[2])} (Discussion 2)", "your problems in Part 1"),
        "3": r(f"{span(bigco + d[3])} (big companies and the phone activity)"),
        "4": r(f"{', '.join(map(str, calls))} (one choice before each rule)"),
        "5": r(f"{span(goodbad)} (good and bad points with company examples) and {span(d[5])} (Discussion 3)",
               "your fixes in Part 2"),
        "6": r(f"{span(d[6])} (the moves) and {', '.join(map(str, rules))} (the four rules)"),
        "7": r(f"{span(ex2)} (FilterLab's plan and the template) and {', '.join(map(str, rules))} (the four rules)"),
        "8": r(f"{span(ex3)} (task, memo template, worked example) and {span(tools)} (the four tools)",
               "your answers in Parts 1, 2, and 5"),
    }


if __name__ == "__main__":
    Path(__file__).resolve().parent.parent.joinpath("slides", "session_3_4_refs.json").write_text(
        json.dumps(slide_refs(), indent=1), encoding="utf-8")
    build(slides, SESSION, TITLE)
