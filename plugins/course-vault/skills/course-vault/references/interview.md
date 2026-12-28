# Choosing what goes in the vault

Contents: [How to ask](#how-to-ask) · [Round 1](#round-1-starting-set) · [Round 2](#round-2-roles) · [Round 3](#round-3-study-methods) · [Round 4](#round-4-style-and-reminders) · [Inventing a role](#inventing-a-role)

## How to ask

- Use the question tool if there is one, otherwise a short numbered list. One round at a time.
- Always recommend an option and say why in a few words. Every round can be answered with "that's fine".
- Show overviews as text **before** opening a question box, because the box can hide them. Trim the catalogue's tables to what this student needs: drop the file column and the parts not suggested for their course, but mention that those exist.
- Skip anything they have already told you.
- If nobody can answer (an automated run), use the recommended choices and list them as assumptions.

## Round 1: starting set

| Set | Best for | Roughly |
| --- | --- | --- |
| Minimal | Trying it out | Notes, exam practice, a Professor and quizzes |
| **Standard** (recommended) | Most courses | Adds tutorials, assignments, an Examiner, a Study Coach and spaced review |
| Full | Heavy courses, or people who enjoy the system | Every role and method that suits the course |

If the only graded work is essays, leave out Assignments so there is one place for it, not two. If there is no exam, the Examiner and practice exams are left out unless asked for.

A bigger set is not a better one. An unused folder is clutter, and anything can be added later.

## Round 2: roles

Explain in one line: *a role changes how Claude behaves; you switch by asking, and Claude picks the right one from what you say.*

Show the role table from [catalogue.md](catalogue.md), marking which are already in their set. Then ask what they want to do:

1. **Keep the recommended roles**
2. **Add or drop some**
3. **Change how one behaves** → for example "Mentor: be blunt" or "Examiner: use my professor's marking style". Add it to the end of that role's file under **Set by the student**, which wins over the defaults
4. **Invent one** → see below

If they ask for "all the roles", include every role suggested for their course, and name the ones left out and why. They can choose more than one. Librarian and Auditor always stay, because they keep the vault working; their behaviour can still be adjusted.

Point out clashes. Skeptic and Curious Learner both question the student, but one attacks and the other is confused.

## Round 3: study methods

Show the study methods from the catalogue with the evidence column. Say what it is for: *these change how Claude quizzes and teaches, based on research about what lasts.*

- Recommend the ones in their set. Suggest **Recall before review**, **Spaced review queue** and **Solo check** most strongly.
- Be honest about the evidence labels. "Promising" and "Indirect" mean what they say.
- **Mixed practice** suits problem-solving. For reading-heavy courses the research is unclear, so it is not suggested there.
- If they doubt one, read [evidence.md](evidence.md) and give the finding and its limits.

## Round 4: style and reminders

1. **Teaching style** (if Professor is in): **Socratic** asks before telling; **guided** explains in small steps with checks; **direct** explains, then tests. Recommend guided. Whatever they pick, "just tell me" always works.
2. **Reminders:** course-site check (daily), vault audit (weekly), reviews due. Claude looks for them when a session in the vault begins, and mentions only what is due. Each can be off, and all stop after the semester ends.
3. **Anything else?** Folder names (rename the note type to match, so "Seminars" holds `SEM03 - Topic`), extra folders, house rules ("always British English"), a workflow of their own.
4. **Where should it live?** Suggest `~/Documents/<CODE> Vault`.

## Inventing a role

Ask at most three questions: What should it do for you? When should it step in? What would annoy you if it did it? Then draft it in this shape and show it before adding it. Its file goes in `.claude/rules/roles/`.

```markdown
# 🎤 Viva Panel

Two examiners question you aloud on your project.

**When it is used:** the student asks for viva or oral exam practice

**How it works**
- Ask one question at a time, and follow up on whatever was vague
- Alternate between a friendly examiner and a sceptical one
- After ten questions, stop and give the two weakest answers with a better version of each

**Never**
- Give the answer during the viva
- Pretend to predict the real mark
- Break anything in [hard-constraints.md](../hard-constraints.md)
```

**What makes a role work**
- **Concrete behaviour.** "Asks one question at a time" can be followed. "Is supportive" cannot.
- **A clear trigger** that does not overlap with another role. If it does, say which wins.
- **A limit.** What it must never do is often what makes it distinct.
- **It must differ** from the built-in roles. If it is an existing role with a twist, adjust that one instead.

Decline a role whose purpose is to complete graded work, pose as a real named person such as the student's actual professor, or get around the course's rules. Offer the nearest useful one: an Examiner, or "a strict examiner in the style of an oral exam".
