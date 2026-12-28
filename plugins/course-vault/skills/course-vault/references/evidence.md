# Evidence behind the study methods

The findings and links students see are in the vault's own `study-methods.md`. This file adds how the evidence was judged and how it shaped the design. Citations were checked against Crossref on 28 Dec 2026. Figures come from abstracts and published summaries, not from a full reading of every paper.

| Method | Main source | Finding | Limit that shaped the design |
| --- | --- | --- | --- |
| Recall before review | Dunlosky 2013; Rowland 2014 | Practice testing rated high-utility; recall beats recognition | Needs earlier exposure, so new topics are taught directly first |
| Spaced review queue | Cepeda 2008; Rawson 2013 | Best gap about 20-40% of a one-week delay, 5-10% of a one-year delay; repeated spaced recall raised exam scores by about a letter grade | Much smaller for multi-step problems. The schedule is our design, built to respect these ranges |
| Solo check | Bastani 2025 | Unrestricted AI: practice +48%, later unaided exam -17% | The routine itself is untested, so it is labelled "Promising" |
| Worked examples | Barbieri 2023 | g = 0.48 in mathematics | Self-explanation prompts reduced the effect, so examples stay uncluttered |
| Mixed practice | Rohrer 2020; Brunmair 2019 | 61% v 38% on a delayed test; g = 0.34 for maths overall | Unclear for expository text, worse for word lists, so only suggested for `math` and `code` |
| Explain why | Bisra 2018 | g = 0.55 | Kept to the key step |
| Confidence check | Rhodes 2011 | Delayed judgements far more accurate (g = 0.93), tiny memory benefit (g = 0.08) | Used to steer study, labelled "Mixed", optional |
| Questions before the lecture | St. Hilaire 2023 | g = 0.54 for what was asked, 0.04 for the rest | Ask only about the most important points |
| Plan and reflect | Gollwitzer 2006 | d = 0.65 for reaching goals in general | Not specific to studying, labelled "Indirect" |

**In favour of AI tutoring when it is designed well:** in a Harvard physics trial, students learned more in less time with a purpose-built AI tutor than in an active-learning class ([Kestin 2025](https://doi.org/10.1038/s41598-025-97652-6)). It gave one step at a time and avoided full solutions. One course, under 200 students.

## What was borrowed from other skills

Ideas only; no text was copied.

- [Education Agent Skills](https://github.com/GarethManning/education-agent-skills) by Gareth Manning (CC BY-SA 4.0): recalling before explanation but not on first exposure, separating assisted from unassisted results, diagnosing an error before correcting it, and weekly review led by the student's own reading of the evidence.
- [Claude for Legal: law student](https://github.com/anthropics/claude-for-legal) by Anthropic: asking what a student can really sustain, labelling estimates, and re-planning from actual sessions.
- [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) by Anthropic: ready-made files for the parts that must be exact, detail loaded only when needed, and a check after every build.

## If a student asks for something the evidence does not support

Such as teaching matched to "learning styles", or relying on highlighting: say briefly what is known, then build what they want if it does no harm. It is their vault.
