#!/usr/bin/env python3
"""List text in plugins/course-vault that the portal's word check could flag. Our reading of its message, not its real rules."""
import os, re, sys
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "plugins", "course-vault")
RULES = {
    "agent, settings or credentials file": r"CLAUDE(\.local)?\.md|AGENTS\.md|\.claude\b(?!-plugin)|\.obsidian|settings\.json|[\w.-]+\.json\b|\.env\b|\.conf\b",
    "settings, hooks, credentials or agents": r"\bhooks?\b|\bagents?\b|\bsubagents?\b|\bpermissions?\b|credentials?|\btokens?\b|\bsecrets?\b|\bapi keys?\b|SessionStart|PreToolUse|PostToolUse",
    "install, download or shell": r"\binstall\w*|\bdownload\w*|\bnpm\b|\bnpx\b|\bpip\b|\bbrew\b|\bcurl\b|\bsudo\b|\bpython3?\b|\bbash\b|\bterminal\b|\bscripts?\b",
    "option or variable": r"(?<![\w-])--[a-z][\w-]+|\$\{?[A-Za-z_]\w+|&#?\w+;|<!--",
    "starts another assistant": r"Claude Code",
    "looks like an address": r"\b(?!md\b)[a-z_]+\.(name|top|type|completed|tags|info|app|dev)\b",
    "link that is not plain": r"\]\([^)\s]*[({<][^)]*\)|\]\(<|\]\([^)]* [^)]*\)",
}
ALLOWED = ("Education Agent Skills", "platform.claude.com/docs")   # credits and their links
hits = 0
for d, _, fs in os.walk(P):
    for f in sorted(fs):
        if not f.endswith((".md", ".json")): continue
        p = os.path.join(d, f)
        for i, line in enumerate(open(p, encoding="utf-8"), 1):
            if any(a in line for a in ALLOWED): continue
            for k, rx in RULES.items():
                for m in re.finditer(rx, line, re.I):
                    hits += 1; print("%s:%d: %s: ...%s..." % (os.path.relpath(p, P), i, k, line[max(0, m.start() - 40):m.end() + 30].strip()))
print("%d possible matches" % hits); sys.exit(bool(hits))
