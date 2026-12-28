#!/usr/bin/env python3
"""Check this vault for problems. Reads only, unless --stamp is given.

  vault_check.py            print findings as a markdown table
  vault_check.py --json     print findings as JSON
  vault_check.py --stamp    also record today as the last audit date
"""
import collections, datetime as dt, json, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SKIP_DIRS = {".obsidian", ".git", ".trash", ".claude", "node_modules"}
ROOT_OK = {"CLAUDE.md", "Home.md", "Syllabus.md", "README - Start Here.md"}
RANK = {"High": 0, "Medium": 1, "Low": 2}


def read(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8", errors="replace") as f:
        return f.read()


def load(name, default):
    try:
        return json.loads(read(".claude", name))
    except FileNotFoundError:
        return default
    except ValueError as e:
        sys.exit("%s is not valid JSON: %s" % (name, e))


def frontmatter(text):
    m = re.match(r"---\r?\n(.*?)\r?\n---", text, re.S)
    if not m:
        return None
    out, key = {}, None
    for line in m.group(1).splitlines():
        k = re.match(r"([\w-]+):\s*(.*)", line)
        if k:
            key = k.group(1)
            out[key] = k.group(2).strip().strip("\"'")
        elif key and line.strip():
            out[key] = (out[key] + " " + line.strip()).strip()
    return out


def as_date(s):
    try:
        return dt.date.fromisoformat((s or "")[:10])
    except ValueError:
        return None


def main():
    args = set(sys.argv[1:])
    if args & {"-h", "--help"}:
        print(__doc__)
        return
    now = as_date(os.environ.get("VAULT_TODAY")) or dt.date.today()
    cfg, schemas = load("course.json", {}), load("schemas.json", {})
    audit = load("audit-config.json", {})
    res = cfg.get("resolved", {})
    folders = res.get("folders", {})
    found = []
    add = lambda sev, check, path, msg: found.append({"severity": sev, "check": check, "path": path, "detail": msg})

    files = []
    for d, ds, fs in os.walk(ROOT):
        ds[:] = [x for x in ds if x not in SKIP_DIRS]
        files += [os.path.relpath(os.path.join(d, f), ROOT).replace(os.sep, "/") for f in fs if not f.startswith(".")]
    notes = [f for f in files if f.endswith(".md") and f != "CLAUDE.md"]
    tpl = folders.get("templates", "Templates") + "/"
    index = collections.defaultdict(list)
    for f in files:
        for k in {f, os.path.basename(f)}:
            index[k.lower()].append(f)
            if k.endswith(".md"):
                index[k[:-3].lower()].append(f)

    planned = {p["note"].lower(): as_date(p.get("date")) for p in res.get("planned", [])}
    inbound, texts, waiting, late = collections.Counter(), {}, set(), {}

    for f in notes:
        if f.startswith(tpl):
            continue
        t = texts[f] = read(f)
        stem, fm = os.path.basename(f)[:-3], frontmatter(t)
        if fm is None or not fm.get("type"):
            add("High", "frontmatter", f, "no frontmatter" if fm is None else "no `type`")
        else:
            s = schemas.get(fm["type"])
            if s:
                miss = [k for k in s["required"] if fm.get(k, "") in ("", "[]")]
                if miss:
                    add("High", "frontmatter", f, "missing " + ", ".join(miss))
                if not re.match(s["name"], re.sub(r" - Solutions$", "", stem)):
                    add("Medium", "naming", f, "expected a name like `%s`" % s["example"])
                home = folders.get(s["section"]) if s["section"] else None
                if home and not f.startswith(home + "/"):
                    add("Medium", "folder", f, "a %s note belongs in `%s/`" % (fm["type"], home))
            if fm["type"] == "lecture" and fm.get("status") == "raw":
                d = as_date(fm.get("date"))
                if d and (now - d).days > 7:
                    add("Medium", "raw-lecture", f, "still raw %d days after the lecture" % (now - d).days)
            if fm["type"] in ("assignment", "essay") and fm.get("status") not in ("submitted", "returned"):
                d = as_date(fm.get("due"))
                if d and d < now:
                    add("Medium", "overdue", f, "due %s but marked `%s`" % (d, fm.get("status")))
        body = re.sub(r"```.*?(```|\Z)", "", t, flags=re.S)
        body = re.sub(r"`[^`\n]*`", "", body)
        if re.search(r"(?<!\\)\\\(|(?<!\\)\\\[|\\begin\{align\}", body):
            add("Low", "maths", f, "uses `\\(`, `\\[` or `align`, which Obsidian does not render")
        body = re.sub(r"\$\$.*?\$\$", "", body, flags=re.S)
        body = re.sub(r"(?<!\\)\$[^$\n]+\$", "", body)
        for raw in re.findall(r"\[\[([^\[\]\n]+?)\]\]", body):
            target = re.split(r"\\?\||#|\^", raw)[0].strip()
            if not target:
                continue
            hits = index.get(target.lower()) or index.get(os.path.basename(target).lower())
            if hits:
                for h in hits:
                    if h != f:
                        inbound[h] += 1
            elif target.lower() in planned:
                d = planned[target.lower()]
                if d and (now - d).days > 7:
                    late[target] = d
                else:
                    waiting.add(target)
            else:
                add("High", "broken-link", f, "`[[%s]]` does not exist" % target)

    for target, d in sorted(late.items()):
        add("Medium", "missing-lecture", target, "lecture was %s and has no note yet" % d)
    for f in texts:
        if "/" in f and not os.path.basename(f).startswith("_") and not inbound[f]:
            add("Medium", "orphan", f, "nothing links here")
        if "/" not in f and f not in ROOT_OK:
            add("Medium", "folder", f, "loose in the vault root")
    seen = collections.defaultdict(list)
    for f in texts:
        seen[os.path.basename(f).lower()].append(f)
    for v in seen.values():
        if len(v) > 1:
            add("Medium", "duplicate-name", v[0], "same name as " + ", ".join(v[1:]))
    everything = "\n".join(texts.values()).lower()
    for f in files:
        if f.lower().endswith(".pdf") and any(f.startswith(folders[k] + "/") for k in ("exams", "tutorials") if k in folders):
            if os.path.basename(f).lower() not in everything:
                add("Medium", "pdf-without-note", f, "no note mentions this PDF")

    if "exams" in folders:
        log = texts.get("%s/_%s.md" % (folders["exams"], folders["exams"]), "")
        part = log.split("## Error log", 1)
        rows = [r for r in (part[1].split("\n## ")[0].splitlines() if len(part) > 1 else []) if r.startswith("|")][2:]
        cells = [re.split(r"(?<!\\)\|", r)[1:-1] for r in rows]
        never = sum(1 for c in cells if len(c) > 1 and c[1].strip() and c[-1].strip() in ("—", "-", ""))
        if never:
            add("High", "error-log", "error log", "%d of %d logged errors never revisited" % (never, len(cells)))

    ignore = audit.get("ignore", [])
    hidden = lambda x: any(i.get("path") == x["path"] and i.get("check") in (x["check"], "*") for i in ignore)
    skipped = sum(1 for x in found if hidden(x))
    found = sorted((x for x in found if not hidden(x)), key=lambda x: (RANK[x["severity"]], x["check"], x["path"]))

    if "--json" in args:
        print(json.dumps({"date": now.isoformat(), "notes": len(texts), "findings": found, "ignored": skipped, "planned_not_written": sorted(waiting)}, indent=1, ensure_ascii=False))
    else:
        if found:
            print("| Severity | Check | Where | Problem |\n| --- | --- | --- | --- |")
            for x in found:
                print("| %(severity)s | %(check)s | %(path)s | %(detail)s |" % x)
        else:
            print("No problems found.")
        print("\n%d notes checked. %d accepted exceptions. %d planned lecture notes not due yet." % (len(texts), skipped, len(waiting)))
    if "--stamp" in args:
        os.makedirs(os.path.join(ROOT, ".claude", "state"), exist_ok=True)
        with open(os.path.join(ROOT, ".claude", "state", "last_audit"), "w") as f:
            f.write(now.isoformat() + "\n")


if __name__ == "__main__":
    main()
