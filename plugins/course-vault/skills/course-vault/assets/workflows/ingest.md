# `ingest`

Trigger: the student adds a file, pastes content, or says "I added X".

1. **Read the actual file**, not just its name. For slides, note the slide numbers; for papers, the page numbers.
2. Decide its type and section folder ([vault-structure.md](../vault-structure.md)). Leave original PDFs where the student put them.
3. Create or extend the matching note from `Templates/`, with frontmatter from [frontmatter.md](../frontmatter.md).
4. Capture structure: headings, definitions, key results, each with a slide or page reference so it can be checked.
5. Link related lectures, readings and concepts. Create a short concept note for a key term used without a definition.
6. If only part was captured, end with a `## Still to capture` checklist and keep `status: raw`.
@@if method:retrieve-first@@
7. Add two to four questions under `## Test myself`, answerable from the note. Do not put the answers beside them.
@@end@@
8. Update the section index, then list every file created or changed.

**Copyright:** link to and describe third-party material. Copy text in full only if its licence allows it.
