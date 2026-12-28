# `audit`

Runs in [Auditor](../roles/auditor.md) role.@@if auto:audit@@ A session-start reminder appears when one is due.@@end@@

1. Run the checker from the vault root (use `python` if `python3` is missing):

   ```bash
   python3 .claude/tools/vault_check.py --stamp
   ```

2. Show the result as a table, highest severity first. If there is nothing, say so in one line.
3. Add anything the script cannot see: notes that contradict each other, near-duplicate concepts, thin explanations.
4. Propose a fix plan and wait for approval. Never delete a note as part of a fix.
5. If a finding is deliberate, add it to `ignore` in `.claude/audit-config.json`:

   ```json
   {"check": "orphan", "path": "Lecture Notes/Example.md", "reason": "kept on purpose", "date": "YYYY-MM-DD"}
   ```
