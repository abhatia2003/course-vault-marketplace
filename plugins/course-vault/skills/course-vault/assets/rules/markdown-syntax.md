# Obsidian markdown

**Links**
- Between notes: `[[Note]]`, `[[Note|shown text]]`, `[[Note#Heading]]`. Never plain markdown links between notes. (Rule files under `.claude/` use normal links.)
- In a table, escape the pipe: `[[Note\|shown text]]`.

**Callouts**

| Callout | Use for |
| --- | --- |
| `[!abstract]` | definitions |
| `[!note]` | results, theorems, key claims |
| `[!example]` | worked examples |
| `[!warning]` | common errors and traps |
| `[!question]` | open questions, things to ask the instructor |
| `[!danger]` | a misconception the student has actually shown |

**Reserved tags:** `#weak`, `#weak/<topic>`, `#revisit`, @@if has:exam@@`#exam-likely`, @@end@@`#unverified`, `#ai-generated`.

@@if trait:math@@
**Maths in notes** (the wrong form does not render)
- Inline `$x^2$`, with no space inside the dollars. Display `$$` on its own lines with a blank line either side.
- Never `\(...\)` or `\[...\]`. Use `aligned`, not `align`.
- In a table, write `\vert` or `\mid`, not a bare pipe. Write money as `\$50`.
- Define each symbol on first use.

@@end@@
@@if pref:plain_chat_math@@
**Maths in chat replies:** use plain text and code spans, such as `n^2` or `Θ(n log n)`. Chat may not render LaTeX.

@@end@@
@@if trait:code@@
**Code** goes in fenced blocks with the language named, and no mixed tabs and spaces. Keep the student's original version as well as the fixed one.
@@end@@
