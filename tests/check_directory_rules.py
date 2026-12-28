#!/usr/bin/env python3
"""Check plugins/course-vault against the text-only rules for unverified publishers.

These are our reading of the portal's published messages. The portal's own Validate is what counts.
"""
import json, os, re, sys
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "plugins", "course-vault")
bad, size, md = [], 0, {}
RESERVED = {"con", "prn", "aux", "nul"} | {a + str(i) for a in ("com", "lpt") for i in range(10)}
CODE = re.compile(r"^\s*(import \w+|from \w+ import|def \w+\(|class \w+[:(]|const |let |var |function |echo |export \w+=|sudo |curl |npm |npx |pip |python3? |bash |sh |git |cp |mv |rm |mkdir |if \[)", re.M)
for d, ds, fs in os.walk(P):
    for x in ds:
        if x in ("node_modules", ".claude", "commands", "agents", "hooks", "egress", "output-styles", "__pycache__") or (x == ".claude-plugin" and d != P):
            bad.append("folder " + os.path.join(d, x))
    for f in fs:
        p = os.path.join(d, f); r = os.path.relpath(p, P); raw = open(p, "rb").read(); ext = os.path.splitext(f)[1].lower()
        if ext in (".png", ".jpg", ".jpeg", ".gif", ".webp"):
            if b"PK\x03\x04" in raw: bad.append(r + ": image looks like it holds a zip")
            continue
        size += len(raw)
        if ext not in (".md", ".txt", ".json", ".yaml", ".yml") and f not in ("LICENSE", ".gitignore"): bad.append(r + ": file type")
        if f.lower() in ("claude.md", "claude.local.md", "agents.md", "hooks.json", ".mcp.json", ".lsp.json", "monitors.json", "package.json", "requirements.txt"): bad.append(r + ": reserved name")
        if any(part.split(".")[0].lower().strip() in RESERVED for part in r.split("/")) or re.search(r'[<>:"|?*\\]|[^\x20-\x7e]', r) or re.search(r"[. ](/|$)", r): bad.append(r + ": file name not portable")
        if raw.startswith(b"#!"): bad.append(r + ": starts with #!")
        if b"\0" in raw: bad.append(r + ": NUL byte")
        t = raw.decode("utf-8")
        if ext == ".json" and re.search(r'"(hooks|env|permissions|command|mcpServers)"\s*:', t): bad.append(r + ": settings in JSON")
        if ext == ".md":
            md[r] = t
            out = re.sub(r"^```.*?^```[ \t]*$", "", t, flags=re.S | re.M)
            for m in CODE.finditer(out): bad.append("%s: code outside a fence: %s" % (r, m.group(0).strip()))
            for m in re.finditer(r"^```(\w+)", t, re.M):
                if m.group(1) not in ("markdown", "yaml", "json"): bad.append("%s: %s code block" % (r, m.group(1)))
            if "@" in t: bad.append(r + ": contains @")
            if re.search(r"(?<!\w)!`", t): bad.append(r + ": ! shell line")
            if re.search(r"\$\{?[A-Z_]{2,}|os\.environ|process\.env", t): bad.append(r + ": reads a variable from the machine")
            if re.search(r"^(allowed-tools|hooks|mcpServers):", t, re.M): bad.append(r + ": tool grant or hook")
if size > 500 * 1024: bad.append("text is %d KiB, limit 500" % (size // 1024))
# links between the plugin's own files (files of the finished vault are written or copied at build time)
made = {"course-context.md", "vault-structure.md", "professor.md"}
for r, t in md.items():
    t = re.sub(r"^```.*?^```[ \t]*$", "", t, flags=re.S | re.M)
    for l in re.findall(r"\]\((?!https?:|#)([^)#\s]+)", t):
        if not os.path.exists(os.path.join(P, os.path.dirname(r), l)) and os.path.basename(l) not in made: bad.append("%s: broken link %s" % (r, l))
j = json.load(open(P + "/.claude-plugin/plugin.json"))
bad += ["plugin.json lacks " + k for k in ("name", "version", "description", "author", "license") if not j.get(k)]
if len(re.sub(r"^```.*?^```", "", md["README.md"], flags=re.S | re.M).split()) < 40: bad.append("README too short")
print("\n".join(bad) if bad else "Text-only rules: no problems found. %d Markdown files, %d KiB of text." % (len(md), size // 1024))
sys.exit(bool(bad))
