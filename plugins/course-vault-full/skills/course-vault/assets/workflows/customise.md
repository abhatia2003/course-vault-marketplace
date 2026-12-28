# `customise vault`

Trigger: the student wants to add, change, rename or switch off a role, rule, workflow, study method, section or reminder, however they phrase it.

1. Say in one line what will change and which file holds it. Ask only if the request is ambiguous.
2. Make the change:

| Change | Where |
| --- | --- |
| Adjust a role or workflow | Edit its file in `.claude/rules/roles/` or `.claude/rules/workflows/` |
| **New role** | New file in `.claude/rules/roles/`, using the shape below |
| New workflow | New file in `.claude/rules/workflows/`, named after its command |
| Study methods | [study-methods.md](../study-methods.md) |
| New rule | [hard-constraints.md](../hard-constraints.md) if it must never be broken, otherwise the file on that topic |
| Reminders | `.claude/vault.conf` (`0` switches one off) |
| Note types or fields | `.claude/schemas.json`, then [frontmatter.md](../frontmatter.md) and `Templates/` to match |
| Audit exceptions | `.claude/audit-config.json` |

3. Update the rule tree in `CLAUDE.md`. A file the tree does not mention will not be read.
4. Report the files changed.

**A new role needs:** a name, when it is used, what it does (three to five concrete behaviours), and what it must never do. If two roles would answer the same request, say which one wins.

To switch something off, remove its line from the tree and leave the file in place, so it can come back.

If the `course-vault` skill is installed, it can also add any built-in role, workflow or method from its catalogue.

**The core rules stay:** confirm before deleting, invent nothing, keep the student's own writing intact, and leave graded work to the student. If a change would remove one, explain why it is there and offer the nearest alternative.
