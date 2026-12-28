# Catalogue

Everything a vault can include. The last column says which starting set it belongs to.

Contents: [Sections](#sections) · [Roles](#roles) · [Workflows](#workflows) · [Study methods](#study-methods) · [Rules](#rules) · [Note types](#note-types)

## Sections

| Folder | What it holds | In |
| --- | --- | --- |
| `Lecture Notes` | One note per lecture, plus concept notes | Always |
| `Exam Practice` (`Practice` if there is no exam) | Past papers, practice sets, and your error log | Always |
| `Templates` | Starter notes for every note type you use | Always |
| `Study Log` | Review queue and study-session log | Standard, Full |
| `Tutorials` | Tutorial or seminar sheets and notes | Standard, Full |
| `Assignments` | Graded work, deadlines and feedback | Standard, Full |
| `Weekly Practice` | Weekly problem sets with a sortable tracker | Full, for maths and coding courses |
| `Additional Readings` | Papers and articles, with a reading queue | Full; Standard for essay courses |
| `Books` | Textbooks and which chapters matter | Full |
| `Labs` | Lab prep, data and reports | Standard, Full, for lab courses |
| `Essays` | Essay plans, thesis statements and feedback | Standard, Full, for essay courses |

## Roles

Files are in `assets/rules/roles/`. For the Professor, copy the one file that matches the chosen style and name the copy `professor.md`.

| Role | What it does | Try saying | File | In |
| --- | --- | --- | --- | --- |
| 🗂 Librarian | Files notes, keeps indexes and links tidy. The default role. | "I added this week's slides" | `librarian` | Always |
| 🔍 Auditor | Checks the vault for broken links, gaps and stale notes. Never deletes on its own. | "audit" | `auditor` | Always |
| 🎓 Professor | Teaches a topic. You choose the style: Socratic, guided or direct. | "teach me week 3" | `professor-socratic`, `-guided` or `-direct` | All sets |
| 📝 Examiner | Sets questions under exam conditions, gives no hints, then marks against a rubric. | "generate exam on weeks 1-4" | `examiner` | Standard, Full; only if the course has an exam |
| 🗓 Study Coach | Decides what to study today from your review queue, weak spots and deadlines. | "plan my study session" | `coach` | Standard, Full |
| 🧭 Mentor | Reads your error log for patterns and tells you plainly what you are avoiding. | "what should I work on, honestly?" | `mentor` | Full |
| 🙋 Curious Learner | Plays a classmate who doesn't get it. You explain; it asks the awkward questions. | "let me teach you this topic" | `learner` | Full |
| ⚖️ Skeptic | Attacks your argument or proof to find the weakest step before a marker does. | "poke holes in this" | `skeptic` | Full; Standard for essay and maths courses |
| 🐛 Debugging Coach | Helps you find the bug yourself: reproduce, narrow down, explain, fix. | "my code fails on this input" | `debugger` | Standard, Full, for coding courses |
| 🧪 Lab Partner | Pre-lab prep, error analysis and report structure. Never invents data. | "help me prep for lab 2" | `labpartner` | Standard, Full, for lab courses |
| ✍️ Writing Tutor | Tests your thesis, structure and evidence. Gives feedback, does not ghost-write. | "feedback on my outline" | `writingtutor` | Standard, Full, for essay courses |
| 🔎 Research Guide | Finds and vets real sources, and records where each came from. | "find readings on this topic" | `researcher` | Full; Standard for essay courses |

## Workflows

Files are in `assets/rules/workflows/`. Leave a workflow out if the role it needs is off.

| Say | What it does | File | Needs | In |
| --- | --- | --- | --- | --- |
| `ingest` | File new material: slides, readings, papers, your own notes | `ingest` | — | Always |
| `audit` | Check the whole vault and propose fixes | `audit` | — | Always |
| `customise vault` | Add, change or switch off roles, rules, workflows and study methods | `customise` | — | Always |
| `teach <topic>` | Learn a topic, then save the result as a note | `teach` | Professor | All sets |
| `quiz me [topic] [n]` | One question at a time, weak spots first | `quiz-me` | — | All sets |
| `study session [minutes]` | A planned session: recall, practise, check alone, log | `study-session` | Study Coach | Standard, Full |
| `mark <file>` | Score an attempt and log each error | `mark` | — | Standard, Full |
| `generate exam <topic>` | Original practice paper at your course's level, solutions kept separate | `generate-exam` | Examiner | Standard, Full; only if the course has an exam |
| `gap check` | Syllabus topics against your notes and practice | `gap-check` | — | Standard, Full |
| `summarise <scope>` | Condensed reference sheet, ending in self-test questions | `summarise` | — | Standard, Full |
| `find questions <topic>` | Source practice from real courses, checked for difficulty | `find-questions` | — | Full |
| `weekly review` | Ten minutes: what the evidence says, and one change for next week | `weekly-review` | Study Coach | Full |
| `log learnings <week>` | Record patterns across finished problems | `log-learnings` | — | Full |
| `sync course site` | Compare the course page with your syllabus and report changes | `sync-course-site` | — | Standard, Full; needs a course homepage |
| `export to notion` | Copy hard-won notes into a Notion database (needs the Notion connector) | `export-notion` | — | Only if asked for |

## Study methods

Each is a section of `assets/rules/study-methods.md`. Spaced review also needs the Study Log folder.

| Method | What happens | Evidence | In |
| --- | --- | --- | --- |
| Recall before review | For topics you have already met, you try from memory before Claude explains | Strong | All sets |
| Spaced review queue | Things you got wrong come back on spaced dates, timed to your exam or the end of term | Strong | Standard, Full |
| Solo check | Sessions end with one question you do with no AI help, logged separately | Promising | Standard, Full |
| Worked examples that fade | New procedures: full example, then a part-finished one, then solo | Good | Standard, Full, for maths and coding and lab courses |
| Mixed practice | Practice sets mix problem types so you must choose the method | Good | Standard, Full, for maths and coding courses |
| Explain why | Short 'why does this step hold?' prompts while you learn | Good | Standard, Full |
| Confidence check | You rate confidence before answering, so you can see where you misjudge | Mixed | Full |
| Questions before the lecture | Two or three questions on the key points before new material | Narrow | Full |
| Plan and reflect | Set when, where and what at the start; one line of reflection at the end | Indirect | Full |

## Rules

Rules never to break, numbered as in `assets/rules/hard-constraints.md`. Delete the ones not chosen, renumber, and add the student's own at the end.

| Rule | In |
| --- | --- |
| 1, 2, 3, 4 | Always |
| 5, 6, 7 | Standard, Full |
| 8, 9 | Full |
| 10 | Full, with a Socratic Professor |

## Note types

Templates are in `assets/templates/`. Copy the ones whose folder is in the vault.

| Type | Name pattern | Folder | Template |
| --- | --- | --- | --- |
| `lecture` | `L03 - Topic Name` | Lecture Notes | Lecture Note |
| `concept` | `Concept name` | Lecture Notes | Concept |
| `practice` | `PS01 - Source - Topic` | Exam Practice | Practice Set |
| `past-paper` | `PP - Institution 2025 - Final` | Exam Practice | Past Paper |
| `summary` | `SUM - Weeks 1-4` | Most relevant | Summary |
| `tutorial` | `TUT03 - Topic Name` | Tutorials | Tutorial |
| `assignment` | `A1 - Topic Name` | Assignments | Assignment |
| `problem` | `Platform 0001 - Title` | Weekly Practice | Practice Problem |
| `learnings-log` | `Week 03` | Weekly Practice | Weekly Learnings |
| `reading` | `Author (2020) - Short Title` | Additional Readings | Reading Note |
| `book` | `Author - Title` | Books | Book Note |
| `lab` | `LAB02 - Topic Name` | Labs | Lab |
| `essay` | `E1 - Working Title` | Essays | Essay |
