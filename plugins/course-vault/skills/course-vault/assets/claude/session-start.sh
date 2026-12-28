#!/bin/bash
# SessionStart hook. Prints short reminders for Claude; prints nothing when
# nothing is due. Settings live in .claude/vault.conf. Needs only bash, sed, awk.
cd "${CLAUDE_PROJECT_DIR:-.}" 2>/dev/null || exit 0
CONF=.claude/vault.conf
STATE=.claude/state
[ -f "$CONF" ] || exit 0

conf() { sed -n "s/^$1=//p" "$CONF" | head -1 | tr -d '"\r'; }
TODAY=${VAULT_TODAY:-$(date +%Y-%m-%d)}

# Day number for a YYYY-MM-DD date, in awk because `date` differs by system.
daynum() {
  echo "$1" | awk -F- 'NF==3 && $1+0>1900 { y=$1+0; m=$2+0; d=$3+0
    if (m<=2) { y--; m+=12 }
    print 365*y+int(y/4)-int(y/100)+int(y/400)+int((153*(m-3)+2)/5)+d }'
}
# overdue <last-date> <every-n-days>
overdue() {
  case "$2" in ''|*[!0-9]*|0) return 1;; esac
  l=$(daynum "$1"); [ -z "$l" ] && return 0
  [ $(( $(daynum "$TODAY") - l )) -ge "$2" ]
}

END=$(conf SEMESTER_END)
if [ -n "$END" ] && [ "$TODAY" \> "$END" ]; then
  exit 0   # semester over: stay quiet
fi

OUT=""
SYNCED=$(sed -n 's/^last_synced:[[:space:]]*//p' Syllabus.md 2>/dev/null | head -1 | tr -d '"\r')
if overdue "$SYNCED" "$(conf SYNC_EVERY_DAYS)"; then
  OUT="$OUT
- Course site check is due (last: ${SYNCED:-never}). Follow .claude/rules/workflows/sync-course-site.md."
fi
AUDITED=$(cat "$STATE/last_audit" 2>/dev/null)
if overdue "$AUDITED" "$(conf AUDIT_EVERY_DAYS)"; then
  OUT="$OUT
- Vault audit is due (last: ${AUDITED:-never}). Follow .claude/rules/workflows/audit.md."
fi
QUEUE=$(conf REVIEW_QUEUE)
if [ "$(conf REVIEW_REMINDER)" = "1" ] && [ -f "$QUEUE" ]; then
  N=$(awk -F'|' -v t="$TODAY" '{ gsub(/\\\|/,"") } $2 ~ /^ *[0-9]+ *$/ { d=$5; gsub(/ /,"",d); if (d!="" && d<=t) n++ } END { print n+0 }' "$QUEUE")
  [ "$N" -gt 0 ] && OUT="$OUT
- $N review item(s) due today. Mention this in one line and offer a quick quiz."
fi
[ -z "$OUT" ] && exit 0
echo "Vault reminders for $TODAY. If the student has asked for something, do that first, then handle these briefly:$OUT"
