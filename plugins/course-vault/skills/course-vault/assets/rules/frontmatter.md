# Frontmatter

Every note starts with YAML frontmatter. The audit reports missing required fields. Never fill a field with a guess: leave it empty.

**lecture**, required: `type`, `lecture`, `date`, `topic`, `status`. Status: raw, processed, reviewed

```yaml
type: lecture
lecture:
date: YYYY-MM-DD
topic:
status: raw
readings: []
tags: [lecture]
```

**concept**, required: `type`

```yaml
type: concept
prerequisites: []
appears_in: []
tags: [concept]
```

**practice**, required: `type`, `source`, `source_url`, `licence`

```yaml
type: practice
source:
source_url:
licence: unknown
date_attempted:
conditions: untimed
score:
solo:
calibration:
topics: []
tags: [practice]
```

**past-paper**, required: `type`, `source`, `source_url`, `licence`

```yaml
type: past-paper
source:
source_url:
licence: unknown
local_pdf:
difficulty_label: unlabelled
date_attempted:
score:
tags: [past-paper]
```

**summary**, required: `type`, `scope`

```yaml
type: summary
scope:
sources: []
tags: [summary]
```

**tutorial**, required: `type`, `tutorial`, `week`, `topic`, `status`. Status: raw, processed, reviewed

```yaml
type: tutorial
tutorial:
week:
topic:
status: raw
source_pdf:
covers: []
tags: [tutorial]
```

**assignment**, required: `type`, `assignment`, `due`, `topics`, `status`. Status: not-started, in-progress, submitted, returned

```yaml
type: assignment
assignment:
due:
weight:
topics: []
status: not-started
submitted:
score:
tags: [assignment]
```

**problem**, required: `type`, `week`, `completed`

```yaml
type: problem
week:
source_url:
difficulty:
topics: []
completed: false
review: false
solo:
date_attempted:
remarks:
tags: [problem]
```

**learnings-log**, required: `type`, `week`, `status`

```yaml
type: learnings-log
week:
status: growing
covers: []
tags: [learnings-log]
```

**reading**, required: `type`, `author`, `year`, `status`. Status: unread, reading, read

```yaml
type: reading
author:
year:
source:
status: unread
priority:
covers: []
tags: [reading]
```

**book**, required: `type`, `author`, `status`

```yaml
type: book
author:
edition:
status: reference
chapters_assigned: []
tags: [book]
```

**lab**, required: `type`, `lab`, `date`, `topic`, `status`. Status: prep, done, reported, returned

```yaml
type: lab
lab:
date: YYYY-MM-DD
topic:
status: prep
report_due:
tags: [lab]
```

**essay**, required: `type`, `due`, `status`. Status: planning, drafting, submitted, returned

```yaml
type: essay
due:
word_limit:
status: planning
question:
sources: []
tags: [essay]
```
