# `audit`

Runs in [Auditor](../roles/auditor.md) role.

1. List every note except those in `Guide/` and `Templates/`, then check them in this order. Search the files; do not judge from memory.

| Check | Severity |
| --- | --- |
| Required fields missing or empty ([frontmatter.md](../frontmatter.md)) | High |
| `[[links]]` to a note that does not exist. Not a finding: links inside code, and planned lectures in [[Syllabus]] whose date has not passed | High |
| Error-log rows with `—` under Revisited | High |
| Notes in the wrong folder or with the wrong name ([vault-structure.md](../vault-structure.md)) | Medium |
| Notes nothing links to | Medium |
| Lecture notes still `raw` a week after the lecture, or lectures over a week ago with no note | Medium |
| Assignments or essays past their due date and not marked submitted | Medium |
| Past-paper or tutorial PDFs that no note mentions | Medium |
| Maths that will not render ([markdown-syntax.md](../markdown-syntax.md)) | Low |
| Notes that contradict each other, near-duplicates, very thin explanations | Low |

2. Leave out anything under Accepted exceptions in [[Vault Settings]].
3. Show the findings as a table, highest severity first. If there is nothing, say so in one line.
4. Propose a fix plan and wait for approval. Never delete a note as part of a fix.
5. Record today as the last audit in [[Vault Settings]].
