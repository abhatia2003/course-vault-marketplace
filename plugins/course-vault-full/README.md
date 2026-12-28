# Course Vault (full edition)

This edition uses a script to build the vault, reminds you automatically when Claude Code starts, and includes tools that check the vault and work out review dates. For a version with no scripts, see `course-vault` in the same marketplace. Install one, not both.

Turns your course information into an Obsidian study vault that Claude can also run. Share a course page, a syllabus or a pasted message. Claude confirms the facts with you, helps you choose what goes in, shows a preview, then builds and checks the vault.

Made for university and college students.

## Try it

- "Set up a study vault for my course. Here's the course page: ..."
- "Here's my syllabus. Build me a vault with the standard set and a direct teaching style."
- "Make a vault for my history module. There's no exam, and I'd like a role that argues with me about sources."
- In a vault you already built: "Add a role that quizzes me like a strict tutor."

## What you can choose

- **Starting set:** Minimal, Standard or Full, and you can change any part of it.
- **Roles:** twelve built in, including Professor, Examiner, Study Coach, Mentor, Skeptic and Writing Tutor. Adjust them or invent your own.
- **Study methods:** nine, each labelled with how strong its evidence is, with links to the research.
- **Everything else:** folders, workflows, teaching style, reminders and your own rules.

Missing or contradictory course details become open questions in your vault. They are never guessed.

## What it runs, writes and fetches

- **Runs:** one Python script on your computer, which uses only Python's standard library and installs nothing.
- **Writes:** a new folder that you choose. It refuses a folder that already has files in it, unless it is a vault it just built that nobody has changed.
- **Fetches:** the course page you share, using Claude's own web tools. If your course page does not give the end of term, Claude may look for your university's academic calendar. The plugin's scripts make no network requests.

The plugin itself has no hooks. **The vault it builds has these parts, which affect Claude only when you work in that folder:**

- `CLAUDE.md` and `.claude/rules/`: the roles, rules and workflows you chose, as plain text you can edit.
- `.claude/settings.json` and `.claude/hooks/session-start.sh`: a reminder when Claude Code starts, only when something is due. It reads local dates and sends nothing. Set the values in `.claude/vault.conf` to `0` to switch it off.
- `.claude/tools/`: two local scripts, one that checks the vault for problems and one that keeps your review dates.

It does not change your permission settings.

If you switch on the optional Notion workflow, Claude copies the notes you choose to your own Notion, using your own Notion connection.

## Your data

Everything stays in the vault folder on your computer, apart from what you share with Claude in the conversation. The author collects nothing.

## Needs

Claude Code, Python 3.8 or later, and [Obsidian](https://obsidian.md) to view the vault. The start-up reminder works only in Claude Code and needs `bash`.

## If something goes wrong

- **"already has something in it":** choose a new or empty folder.
- **`python3` not found:** install Python 3.8 or later. On Windows, try `python`.
- **Claude Code asks whether to trust the folder:** this is expected, because of the reminder script.
- **Links or notes look wrong:** say "audit" inside the vault.

For anything else, open an issue in this plugin's GitHub repository.

## Credits

Research behind the study methods is listed in `skills/course-vault/references/evidence.md`, along with the skills whose ideas helped shape this one. Not affiliated with Obsidian or any university.

Released under the MIT licence.
