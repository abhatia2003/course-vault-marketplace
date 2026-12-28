# Course Vault

Turns your course information into an Obsidian study vault that Claude can also work in. Share a course page, a syllabus or a pasted message. Claude confirms the facts with you, helps you choose what goes in, shows a preview, then builds and checks the vault.

Made for university and college students. This plugin contains only text: one skill with ready-made notes and instructions. It runs nothing on your computer.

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

## What it writes and fetches

- **Writes:** Markdown notes, in a new or empty folder that you choose.
- **Fetches:** the course page you share, using Claude's own web tools. If the page does not give the end of term, Claude may look for your university's academic calendar.

The vault includes a `Vault Guide` note and a `Guide` folder with the roles, rules and workflows you chose. They are ordinary notes that you can read and edit, and they apply only to that vault. The plugin changes nothing outside the vault folder.

To start a session in your vault, choose its folder in Claude and say "open my vault guide". Claude then follows your roles and rules, and mentions anything that is due, such as reviews. Nothing runs in the background.

If you ask for the optional Notion workflow, Claude copies the notes you choose to your own Notion, using your own Notion connection.

## Your data

The vault holds your course information and your own study notes. Claude is told to leave out the names and contact details of staff and other students, but files you add, such as slides, are kept as they are. The vault stays in the folder you choose. Claude processes what you share with it and the files it reads, and the optional Notion workflow copies notes to your own Notion. The author collects nothing.

See the full [privacy policy](PRIVACY.md).

## Needs

Claude with access to a folder on your computer, and [Obsidian](https://obsidian.md) to view the vault.

## If something goes wrong

- **Claude says the folder is not empty:** choose a new or empty one. It never clears a folder to make room.
- **Your course page needs a login:** paste the text or export it as a PDF.
- **Links or notes look wrong:** say "audit" inside the vault.
- **Claude is not following your roles, or gives no reminders:** say "open my vault guide", then check the `Vault Settings` note. They also stop after the end of term.

For anything else, open an issue in this plugin's GitHub repository.

## Credits

The research behind the study methods is listed in the skill's evidence reference, along with the skills whose ideas helped shape this one. Not affiliated with Obsidian or any university.

Released under the MIT licence.
