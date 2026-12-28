# Course profile

Contents: [Reading sources](#reading-sources) · [Format](#format) · [Field notes](#field-notes) · [Course traits](#course-traits)

## Reading sources

**Check the semester first.** Course pages are reused every term. Find the semester the page describes and compare it with the one the student is taking. If they differ, stop and tell the student; do not take dates from it.

**Traps**
- **Hidden text.** Page source often contains last term's content in HTML comments or collapsed sections. Use only what a visitor sees. If you extract text from raw HTML, remove `<!-- -->` blocks first.
- **Struck-out or "TBC" values.** Record the current value, or leave it out and list it under `unknowns`.
- **Two sources disagree.** Do not choose silently. Record the disagreement in `unknowns`, and ask if it affects an exam.
- **Weekday mismatch.** If the source gives a weekday, copy it into `weekday`. The script checks it against the date, which catches wrong-year mistakes.
- **Totals.** Weights that do not add up to 100% mean something was missed, counted twice or is wrong in the source.
- **Login pages** (Canvas, Moodle, Blackboard). Ask for a paste or export. Never ask for a password.
- **JavaScript pages** that come back nearly empty: try a browser tool if there is one, otherwise ask for a paste.

Do not store other students' names, grades or contact details. Staff names and published work contacts are fine.

## Format

Only `course.code` and `course.name` are required. Leave out what is unknown.

```json
{
  "course": {
    "code": "BIO210", "name": "Cell Biology", "institution": "Example University", "level": "2nd year",
    "semester": {"label": "Spring 2027", "start": "2027-01-18", "end": "2027-05-14"},
    "homepage": "https://example.edu/bio210", "retrieved": "2027-01-10",
    "traits": ["lab"],
    "prerequisites": "BIO101", "notation": "", "description": "One or two sentences in your own words.",
    "ai_policy": {"status": "cited", "declare": true, "text": "The course's own wording, short"}
  },
  "logistics": {"Lectures": "Mon 10:00-12:00, Hall 2", "Attendance": "8 of 10 labs"},
  "staff": [{"name": "Dr A. Example", "role": "Lecturer", "weeks": "1-6", "contact": ""}],
  "assessments": [
    {"name": "Midterm", "kind": "exam", "weight": 25, "date": "2027-03-12", "weekday": "Fri",
     "time": "14:00-15:30", "venue": "Hall 2", "open_book": false, "format": "MCQ and short answers", "covers": "Weeks 1-6"},
    {"name": "Lab report 1", "kind": "assignment", "weight": 10, "date": "2027-02-19"}
  ],
  "topics": [{"name": "Membrane transport", "lectures": [2, 3]}],
  "schedule": [
    {"week": 1, "date": "2027-01-18", "topic": "Cells and scale", "reading": "Ch. 1", "other": "No lab"},
    {"week": 8, "kind": "break", "topic": "Reading week"}
  ],
  "books": [{"title": "", "author": "", "edition": "", "role": "Main"}],
  "past_papers": [{"name": "Final 2025", "url": "https://example.edu/f25.pdf", "difficulty": "hard"}],
  "weekly_problems": [{"week": 1, "problems": [{"name": "Problem A", "url": "https://example.org/a"}]}],
  "standing_rules": ["Diagrams must be hand-drawn in the exam"],
  "unknowns": ["Is the final open book? The page and the handout disagree."],
  "sources": ["Course page, read 10 Jan 2027"],
  "vault": {
    "preset": "standard",
    "add": {"roles": ["learner"], "methods": ["confidence"]},
    "remove": {"sections": ["tutorials"]},
    "folders": {"tutorials": "Seminars"},
    "professor_style": "guided",
    "role_notes": {"professor": ["Use clinical examples where possible"]},
    "custom_roles": [], "custom_workflows": [], "custom_sections": [], "custom_rules": [],
    "automation": {"sync_days": 1, "audit_days": 7, "review_reminder": true},
    "plain_chat_math": true, "emoji": true
  }
}
```

## Field notes

- **Dates** are `YYYY-MM-DD`.
- **`kind`** in assessments: `exam`, `assignment` or `other` (participation, attendance). Always set it. The review queue times itself to `exam` dates. If no assessment is an `exam`, the vault leaves out past papers and exam wording.
- **`tentative`**: `true` for a date the source calls provisional or contradicts. The vault shows it as unconfirmed everywhere.
- **`schedule`**: one row per lecture, in order. Lectures are numbered automatically; set `lecture` if the course uses its own numbers, such as `4` or `"3a"`. If the source only gives topics by week, use one row per week and set `lecture` to the week number. Weeks without a lecture use `"kind": "break"`, `"exam"` or `"none"`.
- **`topics.lectures`** are lecture numbers, not weeks.
- **`semester.end`**: last exam date or end of term. All reminders stop after it. If the course page does not say, look for the institution's official academic calendar and list it under `sources`; otherwise leave it out.
- **`unknowns`** appear at the top of the syllabus as questions to settle. Missing dates for exams and assignments, and an unknown AI policy, are added automatically, so do not repeat them.
- **`retrieved`**: the day you read the homepage. Leave it out if there is no homepage.
- **`ai_policy.status`**: `allowed`; `cited` (writing help allowed if acknowledged); `support` (ideas and feedback, but no AI writing); `none` (no AI on graded work); or `unknown`. Set `declare` to `true` if students must declare AI use. If the wording falls between two, choose the stricter and quote it in `text`.
- **`automation`**: days between checks; `0` is off.
- **`note_names`**: renames a note type as well as its folder: `{"tutorial": {"name": "Seminar", "prefix": "SEM"}}` gives `SEM03 - Topic`. Works for `lecture`, `tutorial`, `assignment`, `lab` and `essay`.
- **`custom_sections`**: `{"folder": "Field Trips", "purpose": "Site notes and photos"}`.
- **`custom_workflows`**: `{"command": "weekly recap", "summary": "One line", "steps": ["First", "Second"]}`.
- **`custom_rules`**: plain sentences, added to the never-break list.
- **`emoji`**: `false` removes emojis from every generated file and uses `pass` and `fail` instead of ✅ and ❌.
- **`past_papers`** and **`weekly_problems`** fill the exam and practice indexes with links. Link to papers; do not download them without asking.

## Course traits

Traits decide what the presets include. Work them out from the course content without asking. Use every one that fits; none is fine.

| Trait | When | Brings in |
| --- | --- | --- |
| `math` | proofs, derivations, calculations | mixed practice, worked examples, maths formatting |
| `code` | programming tasks | Debugging Coach, code capture |
| `lab` | practical or experimental work | Lab Partner, lab notes |
| `essay` | essays, close reading, argument | Writing Tutor, Research Guide, Skeptic, essay notes |
