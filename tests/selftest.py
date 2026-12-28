#!/usr/bin/env python3
"""Fast checks for the course-vault scripts. Run: python3 tests/selftest.py"""
import copy, datetime as dt, itertools, json, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "plugins", "course-vault-full", "skills", "course-vault", "scripts"))
import build_vault as B

BASE = {"course": {"code": "XY100", "name": "Test | Course: \"Quoted\"", "institution": "Uni", "traits": [], "homepage": "https://example.edu/xy100", "retrieved": "2027-01-11",
                   "semester": {"label": "S2 2026/27", "start": "2027-01-11", "end": "2027-05-08"}, "ai_policy": {"status": "unknown"}},
        "staff": [{"name": "A. Person", "role": "Lecturer", "weeks": "1-6"}],
        "assessments": [{"name": "Midterm", "kind": "exam", "weight": 40, "date": "2027-03-13", "weekday": "Sat", "open_book": False}, {"name": "Final", "kind": "exam", "weight": 60}],
        "topics": [{"name": "First topic", "lectures": [1]}, "Second topic"],
        "schedule": [{"week": 1, "date": "2027-01-13", "topic": "Intro: what/why?"}, {"week": 2, "date": "2027-01-20", "topic": "More"}, {"week": 7, "kind": "break", "topic": "Recess"}],
        "books": [{"title": "Book", "author": "Author"}], "vault": {}}
fails = []


def ok(name, cond, info=""):
    if not cond:
        fails.append("%s %s" % (name, info))


def run(*a, env=None, cwd=None):
    r = subprocess.run(a, capture_output=True, text=True, env=dict(os.environ, **(env or {})), cwd=cwd)
    return r.returncode, r.stdout + r.stderr


# every combination renders and links cleanly
n = 0
for preset, style in itertools.product(B.PRESETS, B.STYLES):
    for k in range(len(B.TRAITS) + 1):
        for traits in itertools.combinations(B.TRAITS, k):
            for home in (True, False):
                p = copy.deepcopy(BASE)
                p["course"]["traits"] = list(traits)
                if not home:
                    del p["course"]["homepage"]
                p["vault"] = {"preset": preset, "professor_style": style}
                out, r = B.make(p)
                bad = B.self_check(out, r)
                ok("links", not bad, (preset, style, traits, bad[:3]))
                ok("tokens", not any("@@" in t for f, t in out.items() if f.endswith(".md")), (preset, traits))
                n += 1
# each optional part can be removed or added alone
for kind in B.KINDS:
    for x in B.CAT[kind]:
        for how in ("add", "remove"):
            p = copy.deepcopy(BASE)
            p["vault"] = {"preset": "full" if how == "remove" else "minimal", how: {kind: [x["id"]]}}
            out, r = B.make(p)
            bad = B.self_check(out, r)
            ok("%s %s" % (how, x["id"]), not bad, bad[:3])
            n += 1
# a course with no exam never talks about past papers
p = copy.deepcopy(BASE)
p["course"]["traits"] = ["essay"]
p["course"]["ai_policy"] = {"status": "support", "declare": True, "text": "Feedback only"}
p["assessments"] = [{"name": "Essay 1", "kind": "assignment", "weight": 80, "date": "2027-03-13", "tentative": True, "open_book": False, "format": "Closed book"}, {"name": "Participation", "kind": "other", "weight": 20}]
p["vault"] = {"folders": {"tutorials": "Seminars"}, "note_names": {"tutorial": {"name": "Seminar", "prefix": "SEM"}}}
out, r = B.make(p)
allt = "\n".join(t for f, t in out.items() if f.endswith(".md"))
ok("no exam wording", not B.re.search(r"past paper|past-paper|closed-book|examiner\]", allt, B.re.I), B.re.findall(r".*past.paper.*", allt, B.re.I)[:3])
ok("no exam parts", "examiner" not in r["roles"] and "mark" in r["workflows"] and r["folders"]["exams"] == "Practice" and not B.self_check(out, r))
ok("seminar notes", "Templates/Seminar.md" in out and "SEM03 - Topic" in out[".claude/rules/vault-structure.md"] and "| Seminar |" in out["Seminars/_Seminars.md"])
ok("tentative shown", all("13 Mar 2027 (unconfirmed)" in out[f] for f in ("Home.md", "Syllabus.md", ".claude/rules/course-context.md")))
ok("format said once", "Closed book; Closed book" not in allt)
ok("no date asked for participation", "**Participation** due" not in out["Syllabus.md"])
ok("ai policy", "Support only" in allt and "must be declared" in allt)
# split lectures, no emojis, links
p = copy.deepcopy(BASE)
p["schedule"] = [{"week": 3, "topic": "One", "lecture": "3a"}, {"week": 3, "topic": "Two", "lecture": "3b"}, {"week": 4, "topic": "Three"}]
p["topics"] = [{"name": "T", "lectures": ["03b", 4]}]
p["past_papers"] = [{"name": "Final 2025", "url": "https://example.edu/f.pdf"}]
p["weekly_problems"] = [{"week": 1, "problems": [{"name": "A", "url": "https://example.org/a"}, "B"]}]
p["vault"] = {"preset": "full", "emoji": False, "professor_style": "socratic"}
out, r = B.make(p)
ok("split lectures", "[[L03b - Two]], [[L04 - Three]]" in out["Syllabus.md"] and not B.check(p)[0] and not B.self_check(out, r), B.check(p)[0])
ok("no emoji", not [f for f, t in out.items() if f.endswith(".md") and B.re.search("[\U0001F000-\U0001FAFF✅❌⭐⚖✍]", t)])
ok("links", "[Final 2025](https://example.edu/f.pdf)" in out["Exam Practice/_Exam Practice.md"] and "- [ ] [A](https://example.org/a)" in out["Weekly Practice/_Weekly Practice.md"])
p["schedule"][1]["lecture"] = "3a"
ok("reject repeated lecture", B.check(p)[0])
# bad profiles are refused
for name, edit in {"weekday": lambda p: p["assessments"][0].update(weekday="Mon"), "date": lambda p: p["assessments"][0].update(date="2027-02-30"), "id": lambda p: p["vault"].update(add={"roles": ["skeptik"]}),
                   "role": lambda p: p["vault"].update(custom_roles=[{"name": "X"}]), "code": lambda p: p["course"].pop("code")}.items():
    p = copy.deepcopy(BASE)
    edit(p)
    ok("reject " + name, B.check(p)[0])

with tempfile.TemporaryDirectory() as tmp:
    prof, vault = os.path.join(tmp, "p.json"), os.path.join(tmp, "My Vault")
    p = copy.deepcopy(BASE)
    p["course"]["traits"] = ["math", "code"]
    p["vault"] = {"preset": "standard", "folders": {"tutorials": "Seminars"}, "role_notes": {"professor": ["Use football examples"]},
                  "custom_roles": [{"name": "Strict Tutor", "emoji": "🧱", "summary": "Pushes hard.", "when": "I ask for the strict tutor", "does": ["Asks for more detail"], "never": ["Insult the student"]}]}
    json.dump(p, open(prof, "w"))
    script = os.path.join(HERE, "..", "plugins", "course-vault-full", "skills", "course-vault", "scripts", "build_vault.py")
    c, o = run(sys.executable, script, "build", prof, "--out", vault)
    ok("build", c == 0, o)
    c, o = run(sys.executable, script, "build", prof, "--out", vault)
    ok("refuses non-empty", c != 0 and "already has something" in o, o)
    p["course"]["name"] = "Renamed"; json.dump(p, open(prof, "w"))
    c, o = run(sys.executable, script, "build", prof, "--out", vault, "--rebuild")
    ok("rebuild untouched", c == 0 and "Renamed" in open(os.path.join(vault, "Home.md")).read(), o)
    mine = os.path.join(vault, "Lecture Notes", "mine.md"); open(mine, "w").write("x")
    c, o = run(sys.executable, script, "build", prof, "--out", vault, "--rebuild")
    ok("rebuild refuses edited vault", c != 0 and os.path.exists(mine) and "left alone" in o, o)
    os.remove(mine)
    chk = os.path.join(vault, ".claude/tools/vault_check.py")
    c, o = run(sys.executable, chk, env={"VAULT_TODAY": "2027-01-11"})
    ok("fresh vault is clean", "No problems found" in o, o)
    # hook
    hook = lambda day: run("bash", os.path.join(vault, ".claude/hooks/session-start.sh"), env={"CLAUDE_PROJECT_DIR": vault, "VAULT_TODAY": day})[1]
    ok("hook quiet same day after audit", "site check" not in hook("2027-01-11") and "audit is due" in hook("2027-01-11"), hook("2027-01-11"))
    run(sys.executable, chk, "--stamp", env={"VAULT_TODAY": "2027-01-11"})
    ok("hook silent", hook("2027-01-11") == "", hook("2027-01-11"))
    ok("hook sync next day", "site check" in hook("2027-01-12") and "audit" not in hook("2027-01-12"))
    ok("hook month edge", "audit is due" not in hook("2027-01-17") and "audit is due" in hook("2027-01-18"))
    ok("hook after semester", hook("2027-05-09") == "")
    # review queue
    rv = lambda day, *a: run(sys.executable, os.path.join(vault, ".claude/tools/review.py"), *a, env={"VAULT_TODAY": day})
    ok("add", rv("2027-01-13", "add", "What is |x|?", "--topic", "Abs", "--note", "L01 - Intro what why")[0] == 0)
    ok("no duplicate", rv("2027-01-13", "add", "what is |x|?", "--topic", "Abs")[0] != 0)
    ok("not due yet", "Nothing due" in rv("2027-01-13", "due")[1])
    ok("due next day", "What is |x|?" in rv("2027-01-14", "due")[1])
    ok("hook counts despite pipes", "1 review item" in hook("2027-01-14"), hook("2027-01-14"))
    day, gaps = dt.date(2027, 1, 14), []
    while day < dt.date(2027, 3, 13):
        o = rv(day.isoformat(), "log", "1", "pass")[1]
        nxt = dt.date.fromisoformat(o.split("due ")[1][:10])
        gaps.append((nxt - day).days)
        ok("moves forward", nxt > day, o)
        if day < dt.date(2027, 3, 12):
            ok("never skips the exam", nxt < dt.date(2027, 3, 13), (day, nxt))
        day = nxt
    ok("gaps grow", gaps[:3] == [2, 4, 8], gaps)
    ok("fail resets", "1 day gap" in rv("2027-03-20", "log", "1", "fail")[1])
    # audit catches planted problems, and respects exceptions
    ln = os.path.join(vault, "Lecture Notes")
    open(os.path.join(ln, "Bad name.md"), "w").write("---\ntype: lecture\nlecture: 1\n---\n[[Nowhere]] and \\(x\\)\n")
    open(os.path.join(vault, "Loose.md"), "w").write("hi")
    env = {"VAULT_TODAY": "2027-02-20"}
    got = {f["check"] for f in json.loads(run(sys.executable, chk, "--json", env=env)[1])["findings"]}
    ok("audit finds all", {"broken-link", "naming", "frontmatter", "orphan", "folder", "maths", "missing-lecture"} <= got, got)
    json.dump({"ignore": [{"check": "*", "path": "Loose.md"}]}, open(os.path.join(vault, ".claude/audit-config.json"), "w"))
    ok("audit exception", "Loose.md" not in run(sys.executable, chk, env=env)[1])
    # update adds, never overwrites
    cj = os.path.join(vault, ".claude/course.json")
    q = json.load(open(cj)); q["vault"]["add"] = {"roles": ["mentor"], "sections": ["books"]}; json.dump(q, open(cj, "w"))
    lib = os.path.join(vault, ".claude/rules/roles/librarian.md"); open(lib, "a").write("MINE\n")
    c, o = run(sys.executable, script, "update", "--vault", vault)
    cm = open(os.path.join(vault, "CLAUDE.md")).read()
    ok("update", c == 0 and "roles/mentor.md" in cm and os.path.exists(os.path.join(vault, "Books/_Books.md")) and "MINE" in open(lib).read(), o)
    ok("update once", cm.count("roles/mentor.md") == 1 and cm.index("mentor.md") < cm.index("## Workflows"))
    c, o = run(sys.executable, script, "update", "--vault", vault)
    ok("update twice", "Created: nothing" in o, o)
print("%d vaults rendered. %s" % (n, "ALL PASSED" if not fails else "%d FAILED:\n%s" % (len(fails), "\n".join(fails[:25]))))
sys.exit(bool(fails))
