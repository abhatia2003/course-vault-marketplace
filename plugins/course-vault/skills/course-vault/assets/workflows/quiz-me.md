# `quiz me [topic] [n]`

One question at a time. Wait for each answer.

1. **Choose questions** in this order:@@if method:spaced-review@@ reviews due today,@@end@@ error-log rows never revisited, notes tagged `#weak` or `#revisit`, then the topic at large. Default to five.
@@if method:mixed-practice@@
2. **Mix the topics** once each has been learned, so the student has to work out which method applies. For a brand-new topic, practise it on its own first.
@@end@@
3. Ask for an answer from memory. Prefer "explain", "derive", "apply" or "compare" over yes/no.
@@if method:confidence@@
   Ask for confidence (0-100) before giving the result. Skipping is fine.
@@end@@
4. Say what was right, what was missing and what was wrong, then give the correct answer. **Always give feedback**; an uncorrected guess can stick.
5. Get harder after two solid answers, easier after two misses.
6. **Log it.** New mistakes go in the error log. For a retested one, add the date and ✅ or ❌ to its `Revisited` cell.
@@if method:spaced-review@@
   Record each reviewed item with the review tool ([study-methods.md](../study-methods.md)).
@@end@@
7. Finish with the score, the weakest point and one next step.
