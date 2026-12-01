"""Session 3.4 student worksheet and answer key (Word).

Run: python3 scripts/build_session_3_4_worksheet.py
Out: worksheets/session_3_4_worksheet.docx, worksheets/session_3_4_worksheet_answer_key.docx
Part numbers match the "WORKSHEET PART n" labels on the lecture slides.
Discussions: write your own two ideas first, discuss in pairs, then add your partner's different ideas.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import worksheet_lib as W  # noqa: E402
from worksheet_lib import (H1, P, DO, TABLE, ANSWER_BOX, TASK,  # noqa: E402
                           given, head, inp, plain, para, runs)

SESSION = "3.4"
TITLE = "The Open Ecosystem Strategy"
REFS = json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "slides", "session_3_4_refs.json"),
                     encoding="utf-8"))  # written by build_session_3_4_deck.py: run the deck first


def LOOK(part):
    ref = REFS[str(part)]
    ws = f" · **Use:** {ref['worksheet']} of this worksheet." if ref["worksheet"] else ""
    word = "slides" if any(c in ref["slides"].split("(")[0] for c in "–,") or " and " in ref["slides"] else "slide"
    return DO(f"**Look at:** lecture {word} {ref['slides']}.{ws}")


RULES = ("Rule 1 = open the edges, keep the core · Rule 2 = make it worth it for partners to join · "
         "Rule 3 = set clear rules and check quality · Rule 4 = do not compete unfairly with partners")


def cover():
    key = W.ANSWERS
    out = [
        para(runs("Worksheet" + (" – ANSWER KEY" if key else ""), b=True, sz=32,
                  color=W.ANS if key else None), jc="center", before=0),
        para(runs(f"Session {SESSION}: {TITLE}", sz=26), jc="center", before=120, after=200),
        TABLE([[given("Name", b=True), inp("", 1), given("Student ID", b=True), inp("", 1, "s1234567"),
                given("Date", b=True), inp("", 1, "YYYY-MM-DD")]],
              [0.8, 2.2, 1.1, 1.6, 0.7, 1.4], header=False, sz=20),
        TASK("\n• This worksheet has **8 parts**. Each slide shows which part to fill in (for example, “WORKSHEET PART 4”).\n"
             "• Write only in the **yellow** cells. The small blue words in a cell tell you what to write; delete them and write your answer.\n"
             "• **Grey** rows are examples. Do not change them.\n"
             "• **Discussions (Parts 1, 2, 5):** first write your own ideas, then talk with the classmate next to you, "
             "then add your partner's different ideas.\n"
             "• **All other parts:** work alone.\n"
             "• The teacher will ask some students to present from their own worksheet, so finish every part.",
             label="HOW TO USE THIS WORKSHEET"),
    ]
    if key:
        out.append(P("**Teacher copy.** Most answers here are examples; accept other answers with good reasons."))
    return out


def discussion_steps(mine, one):
    return DO(f"**Steps:** (1) **Alone, 3 min:** write {mine} in the “My ideas” rows. "
              f"(2) **Pair, 5 min:** explain your ideas to the classmate next to you, and listen to theirs. "
              f"If your partner has {one} that is different from yours, add it in the “From my partner” rows. "
              f"(3) **Class, 2 min:** some students present from their own worksheet.")


def disc_rows(header, example, mine, partner, hints, label_w=True):
    """Rows: header, grey example, 2 'My idea' rows, 2 'From my partner' rows."""
    rows = [[head("")] + [head(h) for h in header], [given("Example")] + [given(x) for x in example]]
    for k, r in enumerate(mine, 1):
        rows.append([plain(f"My idea {k}", b=True)] + [inp(a, 2, h) for a, h in zip(r, hints)])
    for k, r in enumerate(partner, 1):
        rows.append([plain(f"From my partner {k}", b=True)]
                    + [inp(a, 2, h if k == 1 else "(only if different from mine)") for a, h in zip(r, hints)])
    return rows


def part1():
    rows = disc_rows(
        ["Problem", "Who has this problem?", "Why can't the school fix it alone?"],
        ["There is no AI course", "Students who want to work at AI companies", "Not enough teachers who can teach AI"],
        [("The course I want is full every term", "Students who register late", "Only one teacher teaches it, and hiring takes long"),
         ("New fields such as AI come years late", "Students who want new kinds of jobs", "A new course needs a new teacher")],
        [("Class times clash with my major's courses", "Students with double majors", "Each course runs only once, at one time"),
         ("", "", "")],
        ["a problem for students", "which students?", "because …"])
    return [
        H1("Part 1. Discussion 1 – What is the problem? (10 min)", newpage=True),
        LOOK(1),
        DO("**Goal:** find the problems this closed system causes **for you as a student**. "
           "Think about different sides: **choice, time, new topics, and your future**. Try to write about two different sides. "
           "You will use these problems in Part 2."),
        discussion_steps("your own two problems", "a problem"),
        TABLE(rows, [1.3, 2.6, 2.6, 3.0]),
    ]


def part2():
    rows = disc_rows(
        ["My problem (from Part 1)", "My fix", "Who outside Tunghai could help?", "What must Tunghai keep or check?"],
        ["There is no AI course", "Count an online AI course for credit", "An online course company",
         "Check the course quality first; Tunghai still gives the degree"],
        [("The course I want is full every term", "Take the same course at another university", "Other universities",
          "Which courses count; students' records"),
         ("New fields such as AI come years late", "Company experts teach short courses", "Companies",
          "Review each course plan; grades and credit")],
        [("Class times clash with my major's courses", "Take an online course at any time", "Online course platforms",
          "A Tunghai test and the grade"),
         ("", "", "", "")],
        ["copy a problem from Part 1", "your idea", "a school, company, or person", "what Tunghai keeps or checks"])
    return [
        H1("Part 2. Discussion 2 – How can we fix these problems? (10 min)", newpage=True),
        LOOK(2),
        DO("**Goal:** take your two problems from Part 1 and find a fix for each. Tunghai cannot hire many more teachers, "
           "so think: **who outside Tunghai could help?** And what must Tunghai still keep or check?"),
        discussion_steps("a fix for each of your two problems from Part 1", "a fix"),
        TABLE(rows, [1.2, 2.0, 2.1, 1.9, 2.3], sz=19),
    ]


def part3():
    return [
        H1("Part 3. Find it on your phone (alone, 2 min)", newpage=True),
        LOOK(3),
        DO("Find one thing on your phone that the company did **not** make itself, for example a YouTube video made by a creator, "
           "an app made by a small company, or a LINE sticker set drawn by an artist."),
        TABLE([[head("What is it?"), head("Whose platform is it on?"), head("Who made it?")],
               [given("Example: a LINE sticker set of a cat"), given("LINE"), given("A student artist")],
               [inp("A cooking video", 2, "an app, video, sticker, …"), inp("YouTube", 2, "the company that runs the app or store"),
                inp("A cooking creator", 2, "a person or a small company")]], [3, 3, 3]),
    ]


def part4():
    calls = [
        ("Rule 1 – Airbnb", "A: guests pay hosts directly.\nB: guests pay Airbnb; Airbnb pays the host after check-in.",
         "B", "Payments are part of the core, so Airbnb keeps them and guests feel safe."),
        ("Rule 2 – YouTube", "A: keep all the ad money.\nB: share the ad money with video makers.",
         "B", "Creators keep making videos only if they earn money."),
        ("Rule 3 – Google Play", "A: put every app in the store at once.\nB: review every app first.",
         "B", "Users trust the store, so bad apps must be stopped before users get them."),
        ("Rule 4 – Amazon", "A: use sellers' data to copy their best products.\nB: do not use sellers' private data.",
         "B", "If Amazon copies sellers, sellers stop trusting it and leave."),
    ]
    return [
        H1("Part 4. Your call (alone, during the four rules)", newpage=False),
        LOOK(4),
        DO("Before each rule, the slide shows a real choice. Choose A or B and write one reason **before** the teacher shows "
           "what the company did. Do not change your answer afterwards: any choice is fine, the reason is what counts."),
        TABLE([[head("Rule – company"), head("The choice"), head("My choice"), head("My reason (one sentence)")]]
              + [[plain(r, b=True), plain(q), inp(c, 1, "A or B"), inp(why, 2, "because …")] for r, q, c, why in calls],
              [1.5, 3.5, 0.9, 3.4]),
    ]


def part5():
    hdr = [head(""), head("Good or bad point?"), head("What would happen?"), head("A similar company (good and bad points slides)"),
           head("If bad: which rule stops it, and how?")]
    rows = [hdr, [given("Example"), given("Bad"), given("Some online courses could be poor"), given("Facebook: weak checks"),
                  given("Rule 3: check every course before it gives credit")]]
    mine = [("Good", "Many more courses to choose from", "Android: phones at every price", ""),
            ("Bad", "Partners may leave if the deal is poor", "Unity: partners lost trust", "Rule 2: a fair share; Rule 4: no sudden changes")]
    partner = [("Good", "New courses can open quickly and cheaply", "LEGO Ideas: fans give ideas", ""),
               ("", "", "", "")]
    hints = ["Good / Bad", "a good result or a risk", "company: what happened", "Rule … : … (leave empty if good)"]
    rows.append([plain("My good point", b=True), given("Good")] + [inp(a, 2, h) for a, h in zip(mine[0][1:3], hints[1:3])]
                + [given("(leave empty)")])
    rows.append([plain("My bad point", b=True), given("Bad")] + [inp(a, 2, h) for a, h in zip(mine[1][1:], hints[1:])])
    for k, r in enumerate(partner, 1):
        rows.append([plain(f"From my partner {k}", b=True)]
                    + [inp(a, 2, h if k == 1 else "(only if different)") for a, h in zip(r, hints)])
    return [
        H1("Part 5. Discussion 3 – Open Tunghai: good and bad points (10 min)", newpage=True),
        LOOK(5),
        DO("**Goal:** decide what would get better and what could go wrong if Tunghai let partners offer courses (your ideas in Part 2). "
           "Write **one good point and one bad point** of your own. You will use these answers in Part 8."),
        DO("**Steps:** (1) **Alone, 3 min:** write your good point and your bad point in the “My good point” and “My bad point” rows. "
           "(2) **Pair, 5 min:** explain yours and listen to your partner's. If your partner has a different good or bad point, "
           "add it in the “From my partner” rows. (3) **Class, 2 min:** some students present from their own worksheet."),
        TABLE(rows, [1.2, 0.9, 2.4, 2.4, 2.6]),
    ]


def part6():
    cases = [("(a) A food delivery app lets local restaurants list menus and keeps a share of each order",
              "Restaurants", "Payments, delivery rules, customer data", "Open", "Rules 1, 2"),
             ("(b) A bubble tea shop hires one more staff member", "Nobody", "Everything (its own work)", "Not open", "–"),
             ("(c) A music app lets independent musicians upload songs and pays them per play",
              "Musicians", "The player, payments, rules", "Open", "Rules 1, 2"),
             ("(d) A phone maker makes its phones work only with its own chargers",
              "Nobody", "Everything; closed to outsiders", "Not open", "–")]
    rows = [[head("Move"), head("Who outside adds something?"), head("What does the company keep?"),
             head("Open or not?"), head("Rule")],
            [given("Example: an e-book store lets small publishers sell their own books"), given("Small publishers"),
             given("Payments, price rules, reading app"), given("Open"), given("Rule 1")]]
    rows += [[plain(m)] + [inp(a, 2, "who, or nobody"), inp(b, 2, "what it keeps"), inp(c, 2, "Open / Not open"),
                           inp(d, 2, "1–4, or – if not open")] for m, a, b, c, d in cases]
    return [
        H1("Part 6. Exercise 1 – Open ecosystem or not? (alone, 10 min)", newpage=True),
        LOOK(6),
        DO("For each move, fill in the four yellow cells. **Someone outside adds something + the company keeps the core = open.**"),
        DO(f"**The rules:** {RULES}."),
        TABLE(rows, [3.0, 1.7, 2.1, 1.1, 1.0], sz=19),
    ]


def part7():
    plan = [("1. Creators see buyers' phone numbers and photos", "Bad", "Rule 1", "Creators see only how many filters they sold."),
            ("2. FilterLab keeps 80% of every sale", "Bad", "Rule 2", "Keep about half, or 0% of a new creator's first sales."),
            ("3. New filters go on sale with no review", "Bad", "Rule 3", "Review every filter; reject copied or harmful ones."),
            ("4. FilterLab makes free copies of popular filters", "Bad", "Rule 4", "Never copy; promote the creator's filter instead."),
            ("5. Free filter-making tool, and a week on the home page", "Good", "Rule 2", ""),
            ("6. Three months' notice before rule changes", "Good", "Rule 4", "")]
    rows = [[head("Ryan's plan point"), head("Good or bad?"), head("Rule"), head("Your fix (only if bad)")],
            [given("Example (a food delivery app): restaurants see customers' home addresses forever"), given("Bad"),
             given("Rule 1"), given("Show the address only until the food is delivered.")]]
    rows += [[plain(p), inp(g, 1, "Good / Bad"), inp(r, 1, "Rule 1–4"), inp(f, 2, "one sentence; leave empty if good")]
             for p, g, r, f in plan]
    return [
        H1("Part 7. Exercise 2 – Fix FilterLab's plan (alone, 25 min)", newpage=True),
        LOOK(7),
        DO("FilterLab is a photo app. Its CEO, Ryan Brooks, plans a Filter Store where outside creators sell filters. "
           "The full plan is on the slide."),
        DO("**Step 1:** for each plan point, write Good or Bad, the rule it follows or breaks, and a one-sentence fix for every bad point."),
        DO(f"**The rules:** {RULES}."),
        TABLE(rows, [3.4, 1.0, 1.0, 3.6]),
        DO("**Step 2:** warn the CEO about the **one** most dangerous point. Fill in the sentence: "
           "“The most dangerous point is [number], because [what could happen]. It breaks [rule], so we should [fix].”"),
        ANSWER_BOX("The most dangerous point is 1, because a creator could misuse buyers' phone numbers and photos. "
                   "It breaks Rule 1, so we should show creators only their sales numbers.", 3,
                   hint="The most dangerous point is …, because …. It breaks Rule …, so we should …."),
    ]


def part8():
    plan = [
        ("1. What will Tunghai open? Who are the partners? (Tool 1; your Part 2)", "open [what] to [which partners]",
         "Courses for credit, offered by other universities, online course companies, and company experts."),
        ("2. What will Tunghai keep? (Tool 1)", "the core: …",
         "The degree, the review of every course, grades and students' records."),
        ("3. Why will partners join? (Tool 2)", "customers: … / tools: … / money: …",
         "Customers: thousands of Tunghai students. Tools: Tunghai's online classrooms. Money: a fair share of the course fee."),
        ("4. What is the worst risk, and what check stops it? (Tool 3; your Part 5)", "risk: … / check: …",
         "Risk: poor courses that still give credit. Check: a teacher committee reviews every course before it opens."),
    ]
    memo = [
        ("1. Decision and evidence",
         "We should open [what] to [which partners] because [rule] and [one problem from Part 1 that it solves].",
         "We should open extra courses to other universities and online course companies, because partners can offer "
         "AI and game-design courses fast (Rules 1 and 2), and today students cannot find these courses at Tunghai."),
        ("2. Biggest risk and trade-off", "The weakest point is [risk]. We give up [what we lose] to gain [what we protect or win].",
         "The weakest point is courses of poor quality. We give up some speed and pay for reviews to protect the value of a Tunghai degree (Rule 3)."),
        ("3. Next step and decision rule",
         "In the next six months we will [one action] and measure [one number]. We will change this decision if [result].",
         "In the next six months we will open 10 partner courses and measure students' course ratings. "
         "We will stop a partner's course if its rating is below 3 out of 5 for two terms."),
    ]
    return [
        H1("Part 8. Exercise 3 – Open Tunghai: a proposal to the president (alone, 50 min)", newpage=True),
        LOOK(8),
        DO("**Step 1 (15 min):** plan an “Open Tunghai” where outside partners offer courses for credit. "
           "Use your answers in Parts 1, 2, and 5, and the four tools on the slides."),
        TABLE([[head("Question"), head("Your plan")]] + [[plain(q, b=True), inp(a, 3, h)] for q, h, a in plan], [3.4, 5.6]),
        DO("**Step 2 (20 min):** write a 3-bullet memo to the President of Tunghai University. "
           "In each yellow cell, write the sentence you see in blue, but replace every [bracket] with your own words "
           "and your plan from Step 1. Then delete the blue sentence."),
        TABLE([[head("Bullet"), head("Your memo (To: The President, Tunghai University)")]]
              + [[plain(b, b=True), inp(a, 3, h)] for b, h, a in memo], [2.2, 6.8]),
        DO("**Step 3 (15 min):** the teacher asks some students to present their memo in 2 minutes. Read your three bullets aloud."),
    ]


def submit():
    return [
        H1("Before you leave: submit this worksheet", newpage=False),
        TASK("\n1. Check that every yellow cell is filled in (the second “From my partner” row may stay empty).\n"
             "2. Save this file as a **PDF**.\n"
             "3. Name it **StudentID_FirstName_Open.pdf** (example: s1234567_Kevin_Open.pdf).\n"
             "4. Upload it to **iLearn** by the **end of class**.", label="HOW TO SUBMIT"),
    ]


def blocks():
    return cover() + part1() + part2() + part3() + part4() + part5() + part6() + part7() + part8() + submit()


if __name__ == "__main__":
    out = os.path.join(W.ROOT, "worksheets")
    W.build(blocks, os.path.join(out, "session_3_4_worksheet.docx"))
    W.build(blocks, os.path.join(out, "session_3_4_worksheet_answer_key.docx"), answers=True)
