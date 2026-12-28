# Course Vault marketplace

Turns a university course page, syllabus or pasted message into a personalised Obsidian study vault. There are two editions; install one.

| | [`course-vault`](plugins/course-vault/README.md) | [`course-vault-full`](plugins/course-vault-full/README.md) |
| --- | --- | --- |
| Contains | Text only | Text and scripts |
| Vault is built by | Claude, from ready-made notes | A script, so building is faster and more consistent |
| Roles and rules | Used once you say "open my vault guide" | Loaded automatically in the vault folder |
| Reminders | After Claude opens the vault guide | Automatic when Claude Code starts |
| Vault check and review dates | Claude follows written rules | Scripts |
| Needs | Claude with access to a folder | Claude Code and Python 3.8 or later |

## Install

```bash
claude plugin marketplace add abhatia2003/course-vault-marketplace
claude plugin install course-vault-full@course-vault-marketplace
```

For the text-only edition, use `course-vault` in place of `course-vault-full`. Then start Claude Code and say "set up a study vault for my course".

## Develop

- `python3 tests/selftest.py` checks the full edition's scripts.
- `python3 tests/check_directory_rules.py` and `python3 tests/flagged_words.py` check the text edition.
- `python3 tools/make_directory_edition.py` regenerates the text edition's shared files after a change to the full edition.
- Raise `version` in the plugin's `plugin.json` with every release.
