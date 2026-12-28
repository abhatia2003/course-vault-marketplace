# Course Vault marketplace

A Claude Code marketplace with one plugin: [Course Vault](plugins/course-vault/README.md), which turns a university course page, syllabus or pasted message into a personalised Obsidian study vault.

## Install

```bash
claude plugin marketplace add abhatia2003/course-vault-marketplace
claude plugin install course-vault@course-vault-marketplace
```

Then start Claude Code and say "set up a study vault for my course".

## Develop

Run the checks with `python3 tests/selftest.py`. Raise `version` in `plugins/course-vault/.claude-plugin/plugin.json` with every release.
