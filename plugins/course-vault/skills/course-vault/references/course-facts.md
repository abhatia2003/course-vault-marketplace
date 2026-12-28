# Course facts

Contents: [Reading sources](#reading-sources) · [What to collect](#what-to-collect) · [Course type](#course-type) · [Checks before building](#checks-before-building)

## Reading sources

**Check the semester first.** Course pages are reused every term. Find the semester the page describes and compare it with the one the student is taking. If they differ, stop and tell the student; do not take dates from it.

**Traps**
- **Hidden text.** Page source often contains last term's content in HTML comments or collapsed sections. Use only what a visitor sees. If you extract text from raw HTML, remove `<!-- -->` blocks first.
- **Struck-out or "TBC" values.** Record the current value, or leave it out and list it as an open question.
- **Two sources disagree.** Do not choose silently. Record it as an open question, and ask if it affects an exam.
- **Weekday mismatch.** If the source gives a weekday, check that it matches the date. This catches wrong-year mistakes.
- **Totals.** Weights that do not add up to 100% mean something was missed, counted twice or is wrong in the source.
- **Login pages** (Canvas, Moodle, Blackboard). Ask for a paste or export. Never ask for a password.
- **JavaScript pages** that come back nearly empty: try a browser tool if there is one, otherwise ask for a paste.

**Leave people out.** Do not record the names, email addresses or other contact details of staff or other students. If the student may need them, the course page link is enough.

## What to collect

Leave out what is unknown.

| Fact | Notes |
| --- | --- |
| Course code, name, institution, level | Code and name are the only ones required |
| Semester name, start and end | Reminders stop after the end. If the course page does not say, look for the institution's official academic calendar, and record it as a source |
| Homepage, and the day it was read | |
| Assessments | For each: name, weight, date, time, venue, format, open or closed book, what it covers, and whether it is an **exam**, an **assignment** or **other**, such as participation |
| Topics and schedule | One row per lecture, in order. If the source only gives topics by week, use one row per week and number them by week |
| Lecture numbers | Follow the course's own, such as `3a`. Otherwise number them in order and skip weeks without a lecture |
| Books, past-paper links, weekly problem sets | Link to papers; do not download them without asking |
| AI policy | One of the five below, plus the course's own wording |
| Standing rules | For example "diagrams must be hand-drawn in the exam" |

**AI policy**

| Status | Means | What Claude does with graded work |
| --- | --- | --- |
| Allowed | AI writing is allowed | Helps; the student must understand and stand behind it all |
| Allowed with acknowledgement | AI writing is allowed if cited | Helps, and reminds the student to cite |
| Support only | Ideas and feedback, but no AI writing | Explains and gives feedback; writes nothing for submission |
| None | No AI on graded work | Does not read or discuss the task; teaches the topic with other examples |
| Unknown | The course has not said, or nobody has checked | As *Support only*, and asks the student to find out |

If the wording falls between two, choose the stricter and quote it. Note separately if students must **declare** AI use.

## Course type

Work this out from the content, without asking. A course can be several, or none: **maths** (proofs, calculations), **coding**, **lab** (practical work), **essay** (essays, close reading, argument). The catalogue uses these to decide what suits the course.

## Checks before building

- Every date is a real calendar date, and any weekday given matches it. Use a calendar or date tool, not memory.
- Every date falls within or close to the semester. If not, it may be left over from another one.
- Weights add up to 100%.
- **The source contradicts itself?** Keep its date, mark it *(unconfirmed)* everywhere it appears, and add an open question. Do not quietly correct it.
- Provisional dates are marked *(unconfirmed)* too.
- Each exam or assignment without a date has an open question.
- No exam among the assessments? Leave out the Examiner, practice exams, past papers and `#exam-likely`, and name the practice folder `Practice`.
