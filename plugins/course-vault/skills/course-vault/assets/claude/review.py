#!/usr/bin/env python3
"""Spaced review queue, stored as a markdown table the student can read and edit.

  review.py due [--all]
  review.py add "Question" --topic T [--note "Note name"]
  review.py log ID pass|fail
"""
import argparse, datetime as dt, json, math, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
HEAD = "| ID | Question | Topic | Due | Gap | Passes | Last | Status |\n| --: | --- | --- | --- | --: | --: | --- | --- |"
SECURE_AFTER = 3     # spaced passes before an item counts as secure
FIRST_GAP = 2        # days after the first pass


def today():
    v = os.environ.get("VAULT_TODAY")
    return dt.date.fromisoformat(v) if v else dt.date.today()


def course():
    with open(os.path.join(ROOT, ".claude", "course.json"), encoding="utf-8") as f:
        return json.load(f)


def queue_path(cfg):
    return os.path.join(ROOT, cfg["resolved"]["folders"]["study"], "Review Queue.md")


def next_exam(cfg, now):
    """The next exam, or the end of term if none is dated."""
    dates = []
    for a in cfg.get("assessments", []):
        if a.get("kind", "exam") == "exam" and a.get("date"):
            try:
                d = dt.date.fromisoformat(a["date"])
            except ValueError:
                continue
            if d > now:
                dates.append(d)
    if not dates:
        end = (cfg["course"].get("semester") or {}).get("end")
        if end and dt.date.fromisoformat(end) > now:
            dates.append(dt.date.fromisoformat(end))
    return min(dates) if dates else None


def longest_gap(days_left):
    """Cap on the gap. Cepeda 2008: best gap was about 20-40% of a 1-week delay,
    falling to 5-10% of a 1-year delay. Interpolated between the midpoints."""
    if days_left <= 1:
        return 1
    x = (math.log(days_left) - math.log(7)) / (math.log(365) - math.log(7))
    share = 0.30 + min(max(x, 0), 1) * (0.075 - 0.30)
    return max(1, round(share * days_left))


def load(path):
    text = open(path, encoding="utf-8").read()
    rows = []
    for line in text.split("\n"):
        cells = [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", line)[1:-1]]
        if len(cells) == 8 and cells[0].isdigit():
            rows.append(cells)
    return text, rows


def save(path, text, rows):
    esc = lambda c: re.sub(r"(?<!\\)\|", r"\\|", str(c))
    table = HEAD + "".join("\n| " + " | ".join(esc(c) for c in r) + " |" for r in rows)
    lines, out, done = text.split("\n"), [], False
    for line in lines:
        if line.startswith("|"):
            if not done:
                out.append(table)
                done = True
            continue
        out.append(line)
    if not done:
        out += ["", table, ""]
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(out))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    d = s.add_parser("due"); d.add_argument("--all", action="store_true")
    a = s.add_parser("add"); a.add_argument("question"); a.add_argument("--topic", required=True); a.add_argument("--note", default="")
    l = s.add_parser("log"); l.add_argument("id"); l.add_argument("result", choices=["pass", "fail"])
    o = p.parse_args()
    cfg, now = course(), today()
    path = queue_path(cfg)
    if not os.path.exists(path):
        sys.exit("No review queue at %s. Switch on the spaced review method first." % path)
    text, rows = load(path)

    if o.cmd == "due":
        rows.sort(key=lambda r: (r[3], int(r[0])))
        show = rows if o.all else [r for r in rows if r[3] <= now.isoformat()]
        for r in show:
            print("#%s [%s] %s (due %s, passes %s)" % (r[0], r[2], r[1], r[3], r[5]))
        if not show:
            later = [r[3] for r in rows]
            print("Nothing due. " + ("Next: %s." % min(later) if later else "The queue is empty."))
    elif o.cmd == "add":
        q = " ".join(o.question.split())
        if any(r[1].split(" ([[")[0].lower() == q.lower() for r in rows):
            sys.exit("Already in the queue: " + q)
        n = max([int(r[0]) for r in rows] or [0]) + 1
        if o.note:
            q += " ([[%s]])" % o.note
        due = now + dt.timedelta(days=1)
        rows.append([str(n), q, " ".join(o.topic.split()), due.isoformat(), "1", "0", "—", "learning"])
        save(path, text, rows)
        print("Added #%d, due %s." % (n, due))
    else:
        row = next((r for r in rows if r[0] == o.id.lstrip("#")), None)
        if row is None:
            sys.exit("No item #%s in the queue." % o.id)
        gap, passes = int(row[4]), int(row[5])
        exam = next_exam(cfg, now)
        if o.result == "fail":
            gap, passes = 1, 0
        else:
            # A second pass on the same day is not a spaced pass.
            if row[6][:10] != now.isoformat():
                passes += 1
            gap = FIRST_GAP if passes <= 1 else gap * 2
            gap = min(gap, longest_gap((exam - now).days) if exam else 60)
        due = now + dt.timedelta(days=gap)
        if exam and now < exam <= due:
            due = max(now + dt.timedelta(days=1), exam - dt.timedelta(days=1))
            gap = (due - now).days
        row[3], row[4], row[5] = due.isoformat(), str(gap), str(passes)
        row[6] = now.isoformat() + ((" ✅" if o.result == "pass" else " ❌") if cfg.get("vault", {}).get("emoji", True) else " " + o.result)
        row[7] = "secure" if passes >= SECURE_AFTER else "learning"
        save(path, text, rows)
        print("#%s %s. Next due %s (%d day gap), %s." % (row[0], o.result, due, gap, row[7]))


if __name__ == "__main__":
    main()
