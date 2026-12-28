#!/usr/bin/env python3
"""Build or extend a course vault from a course profile (JSON). Standard library only.

  build_vault.py catalogue [roles|workflows|methods|sections|rules] [--preset P] [--traits math,code]
  build_vault.py validate PROFILE
  build_vault.py preview  PROFILE
  build_vault.py build    PROFILE --out FOLDER     FOLDER must be new or empty
                                                   (--rebuild: replace a vault nobody has edited yet)
  build_vault.py update   --vault FOLDER           add what .claude/course.json now asks for;
                                                   never overwrites an existing file
Profile format: references/course-profile.md
"""
import argparse, datetime as dt, difflib, hashlib, json, os, re, sys
from urllib.parse import urlparse

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "..", "assets")
KINDS = ["sections", "roles", "workflows", "methods", "rules"]
PRESETS = ["minimal", "standard", "full"]
TRAITS = ["math", "code", "lab", "essay"]
STYLES = {"socratic": "Socratic", "guided": "guided", "direct": "direct"}
EMOJI = re.compile("[\U0001F000-\U0001FAFF\u2600-\u2604\u2606-\u27BF\u2B50\uFE0F\u200D]+ ?")
POLICIES = ["allowed", "cited", "support", "none", "unknown"]
DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


def asset(*p):
    with open(os.path.join(ASSETS, *p), encoding="utf-8") as f:
        return f.read()


CAT = json.loads(asset("catalogue.json"))
SCHEMAS = json.loads(asset("schemas.json"))
BY = {k: {x["id"]: x for x in CAT[k]} for k in KINDS}


# ---------- helpers ----------
def cell(v):
    return re.sub(r"(?<!\\)\|", r"\\|", " ".join(str(v if v not in (None, "") else "—").split()))


def table(head, rows, align=None):
    line = lambda r: "| " + " | ".join(r) + " |"
    return "\n".join([line(head), line(align or ["---"] * len(head))] + [line([cell(c) for c in r]) for r in rows])


def yq(v):
    s = "" if v is None else str(v)
    return s if re.fullmatch(r"[\w][\w ./&+-]*", s) and not s.endswith(" ") else json.dumps(s, ensure_ascii=False) if s else ""


def filename(s):
    return " ".join(re.sub(r'[\\/:*?"<>|#^\[\]]+', " ", str(s)).split()).strip(". ")


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def date(s):
    try:
        return dt.date.fromisoformat(s)
    except (TypeError, ValueError):
        return None


def pretty(s):
    d = date(s)
    return "%s %02d %s" % (DAYS[d.weekday()], d.day, d.strftime("%b %Y")) if d else (s or "To be confirmed")


def suits(item, traits):
    return not item.get("traits") or bool(set(item["traits"]) & set(traits))


def has_exam(p):
    """False only when the assessments are known and none is an exam."""
    xs = p.get("assessments", [])
    return not xs or any(a.get("kind", "exam") == "exam" for a in xs)


def weight(a):
    return "%g%%" % a["weight"] if isinstance(a.get("weight"), (int, float)) else a.get("weight")


def when(a):
    return pretty(a.get("date")) + (" (unconfirmed)" if a.get("tentative") and a.get("date") else "")


def style_of(a):
    """Open or closed book plus the format, without saying it twice."""
    book = {True: "Open book", False: "Closed book"}.get(a.get("open_book"))
    fmt = a.get("format") or ""
    return "; ".join(x for x in (None if book and book.lower() in fmt.lower() else book, fmt) if x)


def lecture_label(n):
    """3 -> 03, "3a" -> 03a"""
    m = re.fullmatch(r"0*(\d+)([a-z]?)", str(n).strip().lower())
    return "%02d%s" % (int(m.group(1)), m.group(2)) if m else None


def numbered(p):
    """(label, row) for each schedule row; the label is None when there is no lecture."""
    out, last = [], 0
    for x in p.get("schedule", []):
        label = None
        if x.get("kind", "lecture") == "lecture":
            label = lecture_label(x.get("lecture") or last + 1)
            last = int(label[:2]) if label else last + 1
        out.append((label, x))
    return out


def weblink(x):
    x = {"name": x} if isinstance(x, str) else x
    return "[%s](%s)" % (x["name"], x["url"]) if x.get("url") else x["name"]


def role_summary(i, r):
    if i == "professor":
        return "Teaches a topic in %s style. Say \"just tell me\" to skip the questions." % STYLES[r["style"]] if r["style"] == "socratic" else "Teaches a topic in %s style." % STYLES[r["style"]]
    return BY["roles"][i]["summary"]


def workflow_file(command):
    return slug(re.split(r"[<\[]", command)[0])


def recommended(item, preset, traits, exam=True):
    if item.get("always"):
        return True
    if item.get("wants") == "exam" and not exam:
        return False
    if preset in item.get("presets", []) and suits(item, traits):
        return True
    return bool(set(item.get("also", {}).get(preset, [])) & set(traits))


# ---------- profile ----------
def resolve(p):
    """Turn the student's choices into the exact set of parts. Returns (resolved, warnings)."""
    v, warn, exam = p.get("vault", {}), [], has_exam(p)
    preset, traits = v.get("preset", "standard"), p["course"].get("traits", [])
    add, rem = v.get("add", {}), v.get("remove", {})
    on = {}
    for k in KINDS:
        on[k] = [x["id"] for x in CAT[k] if x.get("always") or x["id"] in add.get(k, [])
                 or (recommended(x, preset, traits, exam) and x["id"] not in rem.get(k, []))]
        for i in rem.get(k, []):
            if BY[k].get(i, {}).get("always"):
                warn.append("%s '%s' is a core part and stays on." % (k[:-1], i))
    if p.get("weekly_problems") and "practice" not in on["sections"] and "practice" not in rem.get("sections", []):
        on["sections"].append("practice")
    style = v.get("professor_style", "guided")
    for w in list(on["workflows"]):
        item, role = BY["workflows"][w], BY["workflows"][w].get("needs_role")
        if item.get("needs") == "homepage" and not p["course"].get("homepage"):
            on["workflows"].remove(w)
            if w in add.get("workflows", []):
                warn.append("'%s' needs a course homepage, so it was left out." % w)
        elif role and role not in on["roles"]:
            if w in add.get("workflows", []) and role not in rem.get("roles", []):
                on["roles"].append(role)
                warn.append("Added the %s role because '%s' uses it." % (BY["roles"][role]["name"], w))
            else:
                on["workflows"].remove(w)
                warn.append("Left out '%s' because the %s role is off." % (w, BY["roles"][role]["name"]))
    for m in list(on["methods"]):
        s = BY["methods"][m].get("needs_section")
        if s and s not in on["sections"]:
            if s in rem.get("sections", []) and m not in add.get("methods", []):
                on["methods"].remove(m)
                warn.append("Left out '%s' because its section is off." % BY["methods"][m]["name"])
            else:
                on["sections"].append(s)
    if "study-session" in on["workflows"] and "study" not in on["sections"]:
        on["sections"].append("study")
    if style != "socratic" or "professor" not in on["roles"]:
        on["rules"] = [r for r in on["rules"] if BY["rules"][r].get("needs_style") != "socratic"]
    order = {k: [x["id"] for x in CAT[k]] for k in KINDS}
    for k in KINDS:
        on[k] = sorted(set(on[k]), key=order[k].index)
    names = v.get("folders", {})
    folders = {s: filename(names.get(s) or (not exam and BY["sections"][s].get("folder_no_exam")) or BY["sections"][s]["folder"]) for s in on["sections"]}
    prefix = v.get("note_names", {}).get("lecture", {}).get("prefix", "L")
    planned = [{"note": "%s%s - %s" % (prefix, n, filename(x["topic"])), "date": x.get("date"), "lecture": n, "week": x.get("week")} for n, x in numbered(p) if n]
    a = v.get("automation", {})
    auto = {"sync": int(a.get("sync_days", 1)) if "sync-course-site" in on["workflows"] else 0,
            "audit": int(a.get("audit_days", 7)),
            "review": bool(a.get("review_reminder", True)) and "spaced-review" in on["methods"]}
    return dict(on, preset=preset, style=style, folders=folders, planned=planned, automation=auto), warn


def check(p):
    """Return (errors, warnings) for a profile."""
    err, warn = [], []
    c = p.get("course") or {}
    for k in ("code", "name"):
        if not c.get(k):
            err.append("course.%s is required." % k)
    for t in c.get("traits", []):
        if t not in TRAITS:
            err.append("Unknown trait '%s'. Use: %s." % (t, ", ".join(TRAITS)))
    v = p.get("vault", {})
    if v.get("preset", "standard") not in PRESETS:
        err.append("vault.preset must be one of: %s." % ", ".join(PRESETS))
    if v.get("professor_style", "guided") not in STYLES:
        err.append("vault.professor_style must be one of: %s." % ", ".join(STYLES))
    for part in ("add", "remove"):
        for k, ids in v.get(part, {}).items():
            if k not in KINDS:
                err.append("vault.%s.%s is not a kind. Use: %s." % (part, k, ", ".join(KINDS)))
                continue
            for i in ids:
                if i not in BY[k]:
                    near = difflib.get_close_matches(i, BY[k], 1)
                    err.append("Unknown %s '%s'.%s" % (k[:-1], i, " Did you mean '%s'?" % near[0] if near else " New ones go in vault.custom_%s." % k))
    for i in v.get("folders", {}):
        if i not in BY["sections"]:
            err.append("vault.folders: unknown section '%s'." % i)
    for i in v.get("role_notes", {}):
        if i not in BY["roles"]:
            err.append("vault.role_notes: unknown role '%s'." % i)
    for t, n in v.get("note_names", {}).items():
        if t not in ("lecture", "tutorial", "assignment", "lab", "essay") or not n.get("name") or not re.fullmatch(r"[A-Z]{1,5}", n.get("prefix", "")):
            err.append("vault.note_names.%s: use lecture, tutorial, assignment, lab or essay, with a name and a prefix of 1-5 capitals." % t)
    for r in v.get("custom_roles", []):
        miss = [k for k in ("name", "summary", "when", "does", "never") if not r.get(k)]
        if miss:
            err.append("Custom role '%s' is missing: %s." % (r.get("name", "?"), ", ".join(miss)))
        elif slug(r["name"]) in BY["roles"] or any(r["name"].lower() == x["name"].lower() for x in CAT["roles"]):
            err.append("Custom role '%s' has the name of a built-in role. Use vault.role_notes to change that one." % r["name"])
    for w in v.get("custom_workflows", []):
        miss = [k for k in ("command", "summary", "steps") if not w.get(k)]
        if miss:
            err.append("Custom workflow '%s' is missing: %s." % (w.get("command", "?"), ", ".join(miss)))
    for s in v.get("custom_sections", []):
        if not s.get("folder") or not s.get("purpose"):
            err.append("Each custom section needs a folder and a purpose.")
    sem = c.get("semester") or {}
    a, z = date(sem.get("start")), date(sem.get("end"))
    for k in ("start", "end"):
        if sem.get(k) and not date(sem[k]):
            err.append("semester.%s '%s' is not a real YYYY-MM-DD date." % (k, sem[k]))
    if a and z and a >= z:
        err.append("The semester ends before it starts.")
    if not z:
        warn.append("No semester end date, so reminders will not stop by themselves.")
    if not sem.get("label"):
        warn.append("No semester label, so a site sync cannot tell when the page moves to a new semester.")
    total, unweighted = 0.0, 0
    for group in ("assessments", "schedule"):
        for x in p.get(group, []):
            label = x.get("name") or x.get("topic")
            if not label:
                err.append("%s: an entry has no %s." % (group, "name" if group == "assessments" else "topic"))
                continue
            d = date(x.get("date"))
            if x.get("date") and not d:
                err.append("%s '%s': '%s' is not a real YYYY-MM-DD date." % (group, label, x["date"]))
            if d and x.get("weekday") and x["weekday"][:3].title() != DAYS[d.weekday()]:
                err.append("%s '%s': %s is a %s, but the source says %s. Check the source." % (group, label, x["date"], DAYS[d.weekday()], x["weekday"]))
            if d and a and z and not (a - dt.timedelta(14) <= d <= z + dt.timedelta(14)):
                warn.append("%s '%s' (%s) is outside the semester. Is it from another semester?" % (group, label, x["date"]))
            if group == "assessments":
                if isinstance(x.get("weight"), (int, float)):
                    total += x["weight"]
                else:
                    unweighted += 1
    if p.get("assessments"):
        if total > 100.01:
            warn.append("Assessment weights add up to %g%%." % total)
        elif not unweighted and total < 99.9:
            warn.append("Assessment weights add up to %g%%, so something may be missing." % total)
    else:
        warn.append("No assessments listed.")
    if not p.get("topics") and not p.get("schedule"):
        warn.append("No topics or schedule yet, so the syllabus will start almost empty.")
    if (c.get("ai_policy") or {}).get("status", "unknown") not in POLICIES:
        err.append("course.ai_policy.status must be one of: %s." % ", ".join(POLICIES))
    if (c.get("ai_policy") or {}).get("status", "unknown") == "unknown":
        warn.append("The course's AI policy is unknown, so Claude will not write anything for graded work.")
    labels = [n for n, x in numbered(p) if x.get("kind", "lecture") == "lecture" and x.get("topic")] if not err else []
    for n in sorted({str(n) for n in labels if n is None or labels.count(n) > 1}):
        err.append("schedule: lecture number %s is %s. Use 3 or \"3a\", each once." % (n, "not readable" if n == "None" else "used twice"))
    h = c.get("homepage")
    if h and urlparse(h).scheme not in ("http", "https"):
        err.append("course.homepage must be a full http(s) address.")
    return err, warn


# ---------- templates ----------
def render(text, flags, values):
    """@@if x@@ ... @@end@@ (x may be 'a|b' or '!a'), then @@value@@."""
    text = re.sub(r"^[ \t]*(@@(?:if [^@]+|end)@@)[ \t]*\n", r"\1", text, flags=re.M)  # tags alone on a line vanish
    out, stack = [], [True]
    for i, part in enumerate(re.split(r"@@(if [^@]+|end)@@", text)):
        if i % 2 == 0:
            if all(stack):
                out.append(part)
        elif part == "end":
            if len(stack) == 1:
                raise ValueError("unmatched end")
            stack.pop()
        else:
            cond = part[3:].strip()
            stack.append(any((o[1:] not in flags) if o.startswith("!") else (o in flags) for o in cond.split("|")))
    if len(stack) != 1:
        raise ValueError("unclosed if")
    text = re.sub(r"@@(\w+)@@", lambda m: values[m.group(1)], "".join(out))
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return renumber(text).strip() + "\n"


def renumber(text):
    n, out, code = 0, [], False
    for line in text.split("\n"):
        if line.lstrip().startswith("```"):
            code = not code
        if line.startswith(("#", "**")):
            n = 0
        m = None if code else re.match(r"\d+\. (.*)", line)
        if m:
            n += 1
            line = "%d. %s" % (n, m.group(1))
        out.append(line)
    return "\n".join(out)


def bullets(xs):
    return "\n".join("- " + " ".join(str(x).split()) for x in xs)


def tree_lines(p, r):
    """Groups of (path, line) for the map in CLAUDE.md."""
    v = p.get("vault", {})
    R = ".claude/rules/"
    ref = [("course-context.md", "exams, staff, AI policy; read before any content work"),
           ("vault-structure.md", "folders and names; read before creating or moving a note"),
           ("frontmatter.md", "fields for each note type; read before writing frontmatter"),
           ("markdown-syntax.md", "links, callouts, maths; read before writing a note"),
           ("study-methods.md", "how practice and review work here; read before teaching or quizzing"),
           ("sourcing-and-calibration.md", "sources and difficulty; read before making or finding questions"),
           ("quality-bar.md", "the standard for anything substantial"),
           ("hard-constraints.md", "rules never to break")]
    roles = [(R + "roles/%s.md" % i, "%s **%s**" % (BY["roles"][i]["emoji"], BY["roles"][i]["name"]), role_summary(i, r)) for i in r["roles"]]
    roles += [(R + "roles/%s.md" % slug(x["name"]), "%s **%s**" % (x.get("emoji", "⭐"), x["name"]), x["summary"] + " Use when: " + x["when"]) for x in v.get("custom_roles", [])]
    wfs = [(R + "workflows/%s.md" % i, "`%s`" % BY["workflows"][i]["command"], BY["workflows"][i]["summary"]) for i in r["workflows"]]
    wfs += [(R + "workflows/%s.md" % workflow_file(x["command"]), "`%s`" % x["command"], x["summary"]) for x in v.get("custom_workflows", [])]
    return [("Reference", [(R + f, "- [%s](%s) — %s" % (f, R + f, t)) for f, t in ref]),
            ("Roles", [(a, "- %s ([file](%s)) — %s" % (b, a, " ".join(c.split()))) for a, b, c in roles]),
            ("Workflows — match the intent, not the exact words", [(a, "- %s ([file](%s)) — %s" % (b, a, " ".join(c.split()))) for a, b, c in wfs])]


# ---------- the vault ----------
def make(p):
    r, _ = resolve(p)
    c, v, F, auto = p["course"], p.get("vault", {}), r["folders"], r["automation"]
    sem, policy = c.get("semester") or {}, c.get("ai_policy") or {}
    label = sem.get("label") or "this semester"
    title = c["name"] if c["code"].lower() in c["name"].lower() else "%s %s" % (c["code"], c["name"])
    flags = {"%s:%s" % (k, i) for k, key in (("role", "roles"), ("wf", "workflows"), ("method", "methods"), ("section", "sections"), ("rule", "rules")) for i in r[key]}
    flags |= {"trait:" + t for t in c.get("traits", [])} | {"style:" + r["style"]}
    flags |= {k for k, ok in (("has:institution", c.get("institution")), ("has:semester", sem.get("label")), ("auto:sync", auto["sync"]),
                              ("auto:audit", auto["audit"]), ("has:exam", has_exam(p)), ("has:homepage", c.get("homepage")), ("pref:plain_chat_math", v.get("plain_chat_math", True) and "math" in c.get("traits", []))) if ok}
    rules = [BY["rules"][i]["text"] for i in r["rules"]] + [" ".join(x.split()) for x in v.get("custom_rules", [])]
    val = {"code": c["code"], "course_title": title, "institution": c.get("institution", ""), "semester_label": label,
           "homepage": c.get("homepage", ""), "style_label": STYLES[r["style"]]}
    val.update({"folder_" + s["id"]: F.get(s["id"], s["folder"]) for s in CAT["sections"]})
    out = {}
    put = lambda path, text: out.__setitem__(path, text if text.endswith("\n") else text + "\n")
    R = ".claude/rules/"

    # rules, roles, workflows
    for f in ("study-methods", "markdown-syntax", "quality-bar", "sourcing-and-calibration"):
        put(R + f + ".md", render(asset("rules", f + ".md"), flags, val))
    for i in r["roles"]:
        t = render(asset("roles", i + ".md"), flags, val)
        if v.get("role_notes", {}).get(i):
            t += "\n**Set by the student** (these win over the defaults above)\n" + bullets(v["role_notes"][i]) + "\n"
        put(R + "roles/%s.md" % i, t)
    for x in v.get("custom_roles", []):
        put(R + "roles/%s.md" % slug(x["name"]), render(asset("roles", "_custom.md"), flags, dict(
            val, role_emoji=x.get("emoji", "⭐"), role_name=x["name"], role_summary=x["summary"], role_when=x["when"], role_does=bullets(x["does"]), role_never=bullets(x["never"]))))
    for i in r["workflows"]:
        put(R + "workflows/%s.md" % i, render(asset("workflows", i + ".md"), flags, val))
    for x in v.get("custom_workflows", []):
        put(R + "workflows/%s.md" % workflow_file(x["command"]), render(asset("workflows", "_custom.md"), flags, dict(
            val, wf_command=x["command"], wf_summary=x["summary"], wf_steps="\n".join("%d. %s" % (n, s) for n, s in enumerate(x["steps"], 1)))))
    put(R + "hard-constraints.md", "# Rules never to break\n\n" + "\n".join("%d. %s" % (n, t) for n, t in enumerate(rules, 1)) +
        "\n\nIf a request conflicts with one of these, name the rule and offer the nearest thing that is allowed.\n")

    # course context
    status = policy.get("status", "unknown")
    meaning = {"none": "**No AI on graded work.** Do not read, discuss or comment on a graded task. Teach the underlying topic with different examples instead.",
               "unknown": "**Unknown.** Ask the student to check. Until then: explain, question and give feedback, but write nothing for submission.",
               "support": "**Support only.** Help with ideas, explanations and feedback as the course allows. Write nothing for submission.",
               "cited": "**Allowed with acknowledgement.** Remind the student to cite Claude's help as the course requires.",
               "allowed": "**Allowed.** The student must still understand and stand behind everything submitted."}
    if status not in meaning:
        status = "unknown"
    ctx = ["# Course context\n", table(["Field", "Value"], [
        ["Course", title], ["Institution", c.get("institution")], ["Level", c.get("level")], ["Semester", "%s%s" % (label, " (%s to %s)" % (sem.get("start") or "start unknown", sem.get("end") or "end unknown") if sem.get("start") or sem.get("end") else "")],
        ["Homepage", c.get("homepage")], ["Assumed background", c.get("prerequisites")], ["Notation follows", c.get("notation")]])]
    ctx += ["\n## AI policy for graded work\n", meaning[status] + ("\n\n**AI use must be declared.** After helping with graded work, add a line to that note under `## AI use`: the date and what you helped with." if policy.get("declare") else "") + (("\n\n> " + " ".join(policy["text"].split())) if policy.get("text") else "")]
    ctx += ["\n## Assessment\n", table(["What", "Weight", "Date", "Format"], [[a["name"], weight(a), when(a), style_of(a)] for a in p.get("assessments", [])]) if p.get("assessments") else "Not known yet."]
    ctx += ["\n## Standing rules for this course\n", bullets(p.get("standing_rules", [])) or "None yet. Add course-specific rules here as they come up."]
    ctx += ["\nIf something needed is missing here, ask once, then record the answer. Do not guess it from the notes.\n\nThe full record is [[Syllabus]]."]
    put(R + "course-context.md", "\n".join(ctx))

    # structure and frontmatter
    custom = [(filename(s["folder"]), s["purpose"]) for s in v.get("custom_sections", [])]
    sects = [(F[s], (not has_exam(p) and BY["sections"][s].get("summary_no_exam")) or BY["sections"][s]["summary"]) for s in r["sections"]] + custom
    types = {t: dict(s) for t, s in SCHEMAS.items() if (s["section"] is None or s["section"] in F) and (t != "past-paper" or has_exam(p))}
    for t, n in v.get("note_names", {}).items():
        if t in types:
            pre, old = re.escape(n["prefix"]), re.match(r"[A-Z]+", types[t]["example"]).group()
            types[t].update(template=n["name"], name=types[t]["name"].replace("^" + old, "^" + pre, 1), example=types[t]["example"].replace(old, n["prefix"], 1))
    put(R + "vault-structure.md", "# Folders and names\n\n" + table(["Folder", "What goes in it"], [["`%s/`" % a, b] for a, b in sects] + [["`Attachments/`", "Book PDFs and images"]]) +
        "\n\n- Each section has an index note starting with `_`. Keep it current, and never rename or delete it.\n- Course PDFs stay beside their notes. Do not move files the student placed.\n- `Home.md`, `Syllabus.md` and `README - Start Here.md` live in the root.\n\n## Names\n\n" +
        table(["Note type", "Pattern", "Folder"], [[t, "`%s`" % s["example"], "`%s/`" % F[s["section"]] if s["section"] else "most relevant section"] for t, s in types.items()]) +
        "\n\nPad numbers with a zero so they sort. Solutions add ` - Solutions` to the name of the question note.\n")
    fm = ["# Frontmatter\n\nEvery note starts with YAML frontmatter. ★ marks required fields; the audit reports missing ones. Never fill a field with a guess: leave it empty.\n"]
    for t, s in types.items():
        fm.append("**%s**%s\n\n```yaml\n---\n%s\n---\n```\n" % (t, " — status: " + s["status"] if s.get("status") else "", "\n".join(
            ("%s: %s" % (k, x.replace("{{date}}", "YYYY-MM-DD"))).rstrip() + ("   # ★" if k in s["required"] else "") for k, x in s["fields"].items())))
    put(R + "frontmatter.md", "\n".join(fm))
    for t, s in types.items():
        put("%s/%s.md" % (F["templates"], s["template"]), "---\n%s\n---\n\n# {{title}}\n\n%s\n" % ("\n".join(("%s: %s" % kv).rstrip() for kv in s["fields"].items()), s["body"].rstrip()))
    put(".claude/schemas.json", json.dumps(types, indent=1, ensure_ascii=False))

    # CLAUDE.md
    groups = tree_lines(p, r)
    val["rule_tree"] = "\n\n".join("## %s\n%s" % (g, "\n".join(l for _, l in ls)) for g, ls in groups)
    val["constraints_short"] = "\n".join("%d. %s" % (n, re.sub(r"\]\((?!http)", "](.claude/rules/", t)) for n, t in enumerate(rules, 1))
    put("CLAUDE.md", render(asset("claude", "CLAUDE.md"), flags, val))

    # README
    say = [['"%s"' % x, y] for x, y in (("I added this week's slides", "Files them and starts a note"), ("teach me week 3", "Teaches it, then saves the explanation"),
            ("quiz me", "Weak spots and due reviews first"), ("study session 45", "Plans and runs a session"), ("mark this", "Scores your attempt and logs mistakes"),
            ("generate exam on weeks 1-4", "Practice paper, with answers in a separate file"), ("gap check", "What you have not covered yet"), ("audit", "Finds broken links and missing pieces"))
           if {"teach me week 3": "teach", "quiz me": "quiz-me", "study session 45": "study-session", "mark this": "mark", "generate exam on weeks 1-4": "generate-exam", "gap check": "gap-check"}.get(x, "audit") in r["workflows"]]
    val["say_table"] = table(["Say", "What happens"], say)
    val["role_table"] = table(["Role", "What it does", "Try"], [["%s %s" % (BY["roles"][i]["emoji"], BY["roles"][i]["name"]), role_summary(i, r), '"%s"' % BY["roles"][i]["try"]] for i in r["roles"]] +
                              [["%s %s" % (x.get("emoji", "⭐"), x["name"]), x["summary"], '"%s"' % (x.get("try") or "be the " + x["name"])] for x in v.get("custom_roles", [])])
    val["change_examples"] = bullets(['"%s"' % x for x in ["Add a role that quizzes me like a strict tutor"]
        + (["Stop the course-site reminders"] if auto["sync"] else ["Remind me when reviews are due"] if "spaced-review" in r["methods"] and not auto["review"] else [])
        + (["Make the Professor just explain things"] if "professor" in r["roles"] and r["style"] != "direct" else []) + ["Never use emojis in my notes"]])
    week = ["**After each lecture:** add the slides, then answer the *Test myself* questions the next day with the note closed."]
    if "spaced-review" in r["methods"]:
        week.append("**Most days:** clear the due reviews. Five minutes is enough." if auto["review"] else "**A few times:** say \"quiz me\" to clear the due reviews. There is no reminder, so pick a regular time.")
    if "study-session" in r["workflows"]:
        week.append("**Two or three times:** a study session that ends with one question done alone.")
    if "mark" in r["workflows"]:
        week.append("**After any practice:** ask Claude to mark it, so mistakes reach the error log.")
    if "weekly-review" in r["workflows"]:
        week.append("**Once:** a weekly review, and one change for next week.")
    val["week"] = bullets(week)
    put("README - Start Here.md", render(asset("claude", "README.md"), flags, val))

    # syllabus and home
    link = {x["lecture"]: x["note"] for x in r["planned"]}
    S = ["---\ntype: syllabus\ncourse: %s\nsemester: %s\nsource_url: %s\nlast_synced: %s\ntags: [syllabus]\n---\n\n# %s\n" % (yq(c["code"]), yq(sem.get("label")), yq(c.get("homepage")), (c.get("homepage") and c.get("retrieved")) or "", title)]
    S.append("The record of truth for this course." + (" Homepage: [%s](%s)." % (c["code"], c["homepage"]) if c.get("homepage") else ""))
    unknown = [(u if isinstance(u, str) else u.get("question", "")) for u in p.get("unknowns", [])]
    unknown += [("When is **%s**?" if a.get("kind", "exam") == "exam" else "When is **%s** due?") % a["name"] for a in p.get("assessments", []) if a.get("kind", "exam") != "other" and not a.get("date") and not any(a["name"].lower() in u.lower() for u in unknown)]
    if status == "unknown" and not any("ai" in re.findall(r"[a-z]+", u.lower()) for u in unknown):
        unknown.append("What is the course's policy on using AI for graded work?")
    if unknown:
        S.append("> [!question] Still to confirm\n" + "\n".join("> - " + " ".join(u.split()) for u in unknown))
    if c.get("description"):
        S.append("## About\n\n" + c["description"].strip())
    if p.get("logistics"):
        S.append("## Logistics\n\n" + table(["Item", "Detail"], [[k, x] for k, x in p["logistics"].items()]))
    if p.get("staff"):
        S.append("## Staff\n\n" + table(["Name", "Role", "Weeks", "Contact"], [[s.get("name"), s.get("role"), s.get("weeks"), s.get("contact")] for s in p["staff"]]))
    if p.get("assessments"):
        S.append("## Assessment\n\n" + table(["What", "Weight", "Date", "Time and place", "Format", "Covers"], [[a["name"], weight(a), when(a),
                 ", ".join(x for x in (a.get("time"), a.get("venue")) if x), style_of(a), a.get("covers")] for a in p["assessments"]], ["---", "--:", "---", "---", "---", "---"]))
    if p.get("topics"):
        rows = []
        for t in p["topics"]:
            t = {"name": t} if isinstance(t, str) else t
            ls = [link[lecture_label(n)] for n in t.get("lectures", []) if lecture_label(n) in link]
            rows.append("- [ ] **%s**%s" % (t["name"], " → " + ", ".join("[[%s]]" % x for x in ls) if ls else ""))
        S.append("## Topics\n\nTick a topic when you can do it alone, not when you have read it.\n\n" + "\n".join(rows))
    if p.get("schedule"):
        rows = []
        for n, x in numbered(p):
            note = "[[%s]]" % link[n] if n else ""
            rows.append([x.get("week"), pretty(x["date"]) if x.get("date") else "", x["topic"], note, x.get("reading"), x.get("other")])
        S.append("## Schedule\n\n" + table(["Week", "Date", "Topic", "Note", "Reading", "Also"], rows))
    if p.get("books"):
        S.append("## Books\n\n" + table(["Book", "Author", "Edition", "Role"], [[b.get("title"), b.get("author"), b.get("edition"), b.get("role")] for b in p["books"]]))
    if p.get("sources"):
        S.append("## Where this came from\n\n" + bullets(p["sources"]))
    put("Syllabus.md", "\n\n".join(s.strip() for s in S))
    key = sorted((a for a in p.get("assessments", []) if a.get("date")), key=lambda a: a["date"])
    H = ["---\ntype: home\ntags: [home]\n---\n\n# %s\n\n%s" % (title, " · ".join(x for x in (c.get("institution"), sem.get("label")) if x))]
    H.append("## Key dates\n\n" + (table(["Date", "What", "Weight", "Detail"], [[when(a), "**%s**" % a["name"], weight(a),
             ", ".join(x for x in (a.get("time"), a.get("venue"), style_of(a)) if x)] for a in key]) if key else "None confirmed yet. See [[Syllabus]]."))
    H.append("## Sections\n\n" + table(["Section", "What's in it"], [["[[_%s]]" % a, b] for a, b in sects if a != F["templates"]]))
    H.append("## Start here\n\n- New to this vault: [[README - Start Here]]\n- Course facts and schedule: [[Syllabus]]" + ("\n- Due reviews: [[Review Queue]]" if "spaced-review" in r["methods"] else ""))
    put("Home.md", "\n\n".join(H))

    # section indexes
    columns = {"lectures": ["Lecture", "Topic", "Status"], "tutorials": ["Tutorial", "Topic", "Status"], "assignments": ["Assignment", "Due", "Status", "Score"], "practice": ["Week", "Problems done", "Learnings"],
               "readings": ["Reading", "Priority", "Status"], "books": ["Book", "Role", "Status"], "labs": ["Lab", "Date", "Status", "Report due"], "essays": ["Essay", "Due", "Status", "Mark"]}
    for s in r["sections"]:
        if s == "templates":
            continue
        head = "---\ntype: index\nsection: %s\ntags: [index]\n---\n\n# %s\n\n%s.\n\n" % (s, F[s], dict(sects)[F[s]].rstrip("."))
        if s == "exams":
            body = ("## Past papers\n\n" + table(["Paper", "Difficulty", "Attempted", "Alone?", "Score"], [[weblink(x), x.get("difficulty"), "", "", ""] for x in p.get("past_papers", [])]) + "\n\n" if has_exam(p) else "") + "## Practice sets\n\n" + table(["Set", "Topics", "Attempted", "Alone?", "Score"], []) + \
                   "\n\n## Error log\n\nEvery mistake worth not repeating. **Revisited** records each later attempt: the date and ✅ or ❌. `—` means not yet.\n\n" + table(["Date", "Question", "What went wrong", "Type", "Fix", "Revisited"], [])
        elif s == "study":
            body = ("- [[Review Queue]]: what to recall, and when\n" if "spaced-review" in r["methods"] else "") + "- [[Session Log]]: what you did, and how you did alone"
        else:
            body = table([v.get("note_names", {}).get(s[:-1], {}).get("name", columns[s][0])] + columns[s][1:], [])
            if s == "lectures":
                body += "\n\nPlanned lectures are in [[Syllabus#Schedule]].\n\n## Concept notes\n" if p.get("schedule") else "\n\n## Concept notes\n"
            if s == "practice":
                body += "\n\nSortable view: [[Practice Tracker.base]]"
                for g in p.get("weekly_problems", []):
                    body += ("\n\n## Assigned problems" if g is p["weekly_problems"][0] else "") + "\n\n**Week %s**\n\n" % g.get("week", "?") + "\n".join("- [ ] " + weblink(x) for x in g.get("problems", []))
        put("%s/_%s.md" % (F[s], F[s]), head + body)
    for a, b in custom:
        put("%s/_%s.md" % (a, a), "---\ntype: index\nsection: custom\ntags: [index]\n---\n\n# %s\n\n%s\n\n%s" % (a, b, table(["Note", "About"], [])))
    if "study" in F:
        if "spaced-review" in r["methods"]:
            put(F["study"] + "/Review Queue.md", "---\ntype: review-queue\ntags: [study]\n---\n\n# Review Queue\n\nAnswer from memory, then check. Claude updates this with its review tool. You can edit the wording or delete a row yourself.\n\n| ID | Question | Topic | Due | Gap | Passes | Last | Status |\n| --: | --- | --- | --- | --: | --: | --- | --- |")
        put(F["study"] + "/Session Log.md", "---\ntype: session-log\ntags: [study]\n---\n\n# Session Log\n\n**Assisted** is what you managed with help; **alone** is without. Trust the second one.\n\n" + table(["Date", "Minutes", "Topics", "Assisted", "Alone", "Next"], []))
    if "practice" in F:
        view = lambda name, extra: "  - type: table\n    name: %s\n%s    order:\n      - file.name\n      - week\n      - difficulty\n      - topics\n      - completed\n      - review\n      - solo\n      - remarks\n    sort:\n      - property: week\n        direction: ASC\n" % (name, extra)
        only = lambda e: "    filters:\n      and:\n        - %s\n" % e
        put(F["practice"] + "/Practice Tracker.base", "filters:\n  and:\n    - file.inFolder(%s)\n    - note.type == \"problem\"\nviews:\n%s%s%s" % (json.dumps(F["practice"]), view("All problems", ""), view("To do", only("note.completed == false")), view("Review again", only("note.review == true"))))

    # machinery
    put(".claude/vault.conf", "# Reminders shown when Claude starts. Days between checks; 0 = off.\nSYNC_EVERY_DAYS=%d\nAUDIT_EVERY_DAYS=%d\nREVIEW_REMINDER=%d\nREVIEW_QUEUE=%s\n# No reminders after this date\nSEMESTER_END=%s\n" % (
        auto["sync"], auto["audit"], auto["review"], F.get("study", "Study Log") + "/Review Queue.md", sem.get("end") or ""))
    settings = {"hooks": {"SessionStart": [{"matcher": "startup|resume", "hooks": [{"type": "command", "command": "bash \"$CLAUDE_PROJECT_DIR/.claude/hooks/session-start.sh\"", "statusMessage": "Checking what is due..."}]}]}}
    put(".claude/settings.json", json.dumps(settings, indent=2))
    put(".claude/hooks/session-start.sh", asset("claude", "session-start.sh"))
    put(".claude/tools/vault_check.py", asset("claude", "vault_check.py"))
    if "spaced-review" in r["methods"]:
        put(".claude/tools/review.py", asset("claude", "review.py"))
    put(".claude/audit-config.json", json.dumps({"ignore": []}, indent=1))
    put(".claude/course.json", json.dumps(dict(p, resolved=r), indent=1, ensure_ascii=False))
    if v.get("emoji", True) is False:
        for f in [f for f in out if f.endswith(".md")]:
            out[f] = EMOJI.sub("", out[f].replace("✅", "`pass`").replace("❌", "`fail`"))
    put(".obsidian/app.json", json.dumps({"attachmentFolderPath": "Attachments", "alwaysUpdateLinks": True, "useMarkdownLinks": False}, indent=1))
    put(".obsidian/templates.json", json.dumps({"folder": F["templates"], "dateFormat": "YYYY-MM-DD"}, indent=1))
    put(".obsidian/core-plugins.json", json.dumps({k: True for k in ("file-explorer", "global-search", "switcher", "graph", "backlink", "outgoing-link", "tag-pane", "properties", "page-preview", "templates", "command-palette", "outline", "word-count", "file-recovery", "bases")}, indent=1))
    return out, r


def self_check(out, r):
    """Every link the generator wrote must lead somewhere."""
    bad, names = [], {os.path.basename(k)[:-3].lower() for k in out if k.endswith(".md")} | {os.path.basename(k).lower() for k in out}
    names |= {x["note"].lower() for x in r["planned"]}
    for path, text in out.items():
        if not path.endswith(".md"):
            continue
        body = re.sub(r"```.*?```|`[^`\n]*`", "", text, flags=re.S)
        for t in re.findall(r"\]\((?!https?:)([^)#\s]+)\)", body):
            if os.path.normpath(os.path.join(os.path.dirname(path), t)).replace(os.sep, "/") not in out:
                bad.append("%s links to missing %s" % (path, t))
        if path == "CLAUDE.md" or path.startswith(".claude"):
            continue
        for t in re.findall(r"\[\[([^\]|#\\]+)", body):
            if t.strip().lower() not in names:
                bad.append("%s links to missing [[%s]]" % (path, t))
    return bad


# ---------- commands ----------
def load_profile(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        sys.exit("No profile at %s." % path)
    except ValueError as e:
        sys.exit("The profile is not valid JSON: %s" % e)


def report(p):
    err, warn = check(p)
    if not err:
        warn += resolve(p)[1]
    for e in err:
        print("ERROR: " + e)
    for w in warn:
        print("Note: " + w)
    if err:
        sys.exit("Fix %d error(s) in the profile, then run this again." % len(err))


def show_catalogue(kind, preset, traits, exam=True):
    heads = {"sections": ["Section", "What it holds"], "roles": ["Role", "What it does", "Try saying"], "workflows": ["Say", "What it does"], "methods": ["Study method", "What happens", "Evidence"], "rules": ["Rule"]}
    for k in ([kind] if kind else KINDS):
        rows = []
        for x in CAT[k]:
            mark = "Always" if x.get("always") else "Yes" if recommended(x, preset, traits, exam) else "Optional" if suits(x, traits) else "Not suggested for this course"
            row = {"sections": lambda: [x["folder"], x["summary"]], "roles": lambda: [x["emoji"] + " " + x["name"], x["summary"], '"%s"' % x["try"]], "workflows": lambda: ["`%s`" % x["command"], x["summary"]],
                   "methods": lambda: [x["name"], x["summary"], x["evidence"]], "rules": lambda: [re.sub(r" ?\(\[[^)]*\)\)", "", re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", x["text"]))]}[k]()
            rows.append(row + [mark, "`%s`" % x["id"]])
        print("## %s\n\n%s\n" % (k.title(), table(heads[k] + ["In your %s set" % preset, "id"], rows)))


def preview(p):
    report(p)
    out, r = make(p)
    v = p.get("vault", {})
    print("\nPreset: %s · Professor style: %s\n" % (r["preset"], r["style"] if "professor" in r["roles"] else "no Professor"))
    print("Folders:   " + ", ".join(list(r["folders"].values()) + [s["folder"] for s in v.get("custom_sections", [])] + ["Attachments"]))
    print("Roles:     " + ", ".join([BY["roles"][i]["name"] for i in r["roles"]] + [x["name"] + " (yours)" for x in v.get("custom_roles", [])]))
    print("Workflows: " + ", ".join([BY["workflows"][i]["command"] for i in r["workflows"]] + [x["command"] + " (yours)" for x in v.get("custom_workflows", [])]))
    print("Methods:   " + (", ".join(BY["methods"][i]["name"] for i in r["methods"]) or "none"))
    print("Rules:     %d never to break%s" % (len(r["rules"]) + len(v.get("custom_rules", [])), ", %d yours" % len(v["custom_rules"]) if v.get("custom_rules") else ""))
    a = r["automation"]
    print("Reminders: site check %s, audit %s, due reviews %s" % (*("every %d day(s)" % x if x else "off" for x in (a["sync"], a["audit"])), "on" if a["review"] else "off"))
    print("Files:     %d" % len(out))


def write(root, out):
    for path, text in out.items():
        full = os.path.join(root, *path.split("/"))
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
        if path.endswith((".sh", ".py")):
            os.chmod(full, 0o755)


MANIFEST = ".claude/state/built.json"
digest = lambda b: hashlib.sha1(b).hexdigest()


def untouched(root):
    """Files from the last build, or None if anything was added or changed since."""
    path = os.path.join(root, *MANIFEST.split("/"))
    if not os.path.exists(path):
        return None
    made = load_profile(path)
    for d, _, fs in os.walk(root):
        for f in fs:
            rel = os.path.relpath(os.path.join(d, f), root).replace(os.sep, "/")
            if rel in (MANIFEST, ".claude/state/last_audit") or f == ".DS_Store" or "__pycache__" in rel:
                continue
            with open(os.path.join(d, f), "rb") as h:
                if made.get(rel) != digest(h.read()):
                    return None
    return list(made)


def build(p, dest, rebuild=False):
    report(p)
    dest = os.path.abspath(os.path.expanduser(dest))
    full = os.path.isdir(dest) and [x for x in os.listdir(dest) if x != ".DS_Store"]
    stale = untouched(dest) if full and rebuild else []
    if rebuild and full and stale is None:
        sys.exit("Files in %s were added or changed since it was built, so it was left alone. Edit it by hand, or use update." % dest)
    if os.path.isfile(dest) or (full and not rebuild):
        sys.exit("%s already has something in it. Choose a new or empty folder; nothing was changed." % dest)
    out, r = make(p)
    bad = self_check(out, r)
    if bad:
        sys.exit("Internal problem, nothing was written:\n" + "\n".join(bad))
    for f in stale:
        if f not in out:
            os.remove(os.path.join(dest, f))
            try:
                os.removedirs(os.path.dirname(os.path.join(dest, f)))
            except OSError:
                pass
    out[MANIFEST] = json.dumps({k: digest(x.encode("utf-8")) for k, x in out.items()}, indent=1)
    write(dest, out)
    os.makedirs(os.path.join(dest, "Attachments"), exist_ok=True)
    print("\nBuilt %d files in %s" % (len(out), dest))


def update(root):
    root = os.path.abspath(os.path.expanduser(root))
    p = load_profile(os.path.join(root, ".claude", "course.json"))
    report(p)
    out, r = make(p)
    config = {".claude/course.json"}
    new = {k: t for k, t in out.items() if k not in config and not os.path.exists(os.path.join(root, *k.split("/")))}
    # schemas: add new note types, keep the student's edits
    sp = os.path.join(root, ".claude", "schemas.json")
    mine = load_profile(sp) if os.path.exists(sp) else {}
    extra = {t: s for t, s in json.loads(out[".claude/schemas.json"]).items() if t not in mine}
    changed = []
    if extra and mine:
        new[".claude/schemas.json"] = json.dumps(dict(mine, **extra), indent=1, ensure_ascii=False)
        changed.append(".claude/schemas.json")
    # CLAUDE.md: add lines for files it does not mention yet
    cp = os.path.join(root, "CLAUDE.md")
    if os.path.exists(cp):
        with open(cp, encoding="utf-8") as f:
            text = before = f.read()
        for group, lines in tree_lines(p, r):
            fresh = [l for path, l in lines if path not in text and path in new]
            head = "## " + group
            if fresh and head in text:
                a, b = text.split(head, 1)
                m = re.search(r"\n(?=\n*(?:## |<!-- rule-tree:end))", b)
                cut = m.start() if m else len(b)
                text = a + head + b[:cut].rstrip() + "\n" + "\n".join(fresh) + b[cut:]
            elif fresh:
                print("Add these lines to CLAUDE.md yourself, its '%s' heading is gone:\n%s" % (group, "\n".join(fresh)))
        if text != before:
            new["CLAUDE.md"] = text
            changed.append("CLAUDE.md")
    old = set(p.get("resolved", {}).get("folders", {}).items())
    moved = [(k, x) for k, x in old if k in r["folders"] and r["folders"][k] != x]
    if moved:
        sys.exit("Renaming a folder needs care: rename it in Obsidian first so links update, then edit the rule files that name it. Nothing was changed.")
    new[".claude/course.json"] = json.dumps(dict(p, resolved=r), indent=1, ensure_ascii=False)
    write(root, new)
    created = sorted(k for k in new if k not in changed and k not in config)
    print("\nCreated: " + (", ".join(created) or "nothing"))
    print("Extended: " + (", ".join(changed) or "nothing"))
    kept = [f for f in out if f.startswith(".claude/rules/") and f not in new and f.split("/")[-1] in ("hard-constraints.md", "study-methods.md", "vault-structure.md", "frontmatter.md")]
    print("Left as they are; edit by hand if the change affects them: " + ", ".join(kept))
    off = [f for d in ("roles", "workflows") for f in sorted(os.listdir(os.path.join(root, ".claude", "rules", d))) if ".claude/rules/%s/%s" % (d, f) not in out and f.endswith(".md")]
    if off:
        print("In the vault but not in the profile (made by hand, or switched off): " + ", ".join(off))


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = a.add_subparsers(dest="cmd", required=True)
    c = s.add_parser("catalogue")
    c.add_argument("kind", nargs="?", choices=KINDS)
    c.add_argument("--preset", default="standard", choices=PRESETS)
    c.add_argument("--traits", default="")
    for n in ("validate", "preview", "build"):
        x = s.add_parser(n)
        x.add_argument("profile")
        if n == "build":
            x.add_argument("--out", required=True)
            x.add_argument("--rebuild", action="store_true")
    c.add_argument("--no-exam", action="store_true")
    s.add_parser("update").add_argument("--vault", required=True)
    o = a.parse_args()
    if o.cmd == "catalogue":
        show_catalogue(o.kind, o.preset, [t for t in o.traits.split(",") if t], not o.no_exam)
    elif o.cmd == "validate":
        report(load_profile(o.profile))
        print("The profile is valid.")
    elif o.cmd == "preview":
        preview(load_profile(o.profile))
    elif o.cmd == "build":
        build(load_profile(o.profile), o.out, o.rebuild)
    else:
        update(o.vault)


if __name__ == "__main__":
    main()
