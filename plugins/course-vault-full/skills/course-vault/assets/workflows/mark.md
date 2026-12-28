# `mark <file>`

@@if role:examiner@@
Runs in [Examiner](../roles/examiner.md) role.
@@end@@
@@if !role:examiner@@
Mark as a fair, plain-spoken examiner would.
@@end@@

1. Find the official mark scheme if there is one. Otherwise write a rubric and show it first, labelled as yours.
2. Ask whether the attempt was done alone or with help, and record it (`solo: true` or `false`).
3. Score each part with a reason. Call each lost mark **conceptual**, **slip** or **presentation**.
4. Ask where the student thinks it went wrong, then give the correct approach.
5. Add each error to the error log in `_@@folder_exams@@.md`, with `—` under `Revisited`. A repeat of an old error also gets the date and ❌ on the old row.
@@if method:spaced-review@@
6. Queue the conceptual errors for spaced review.
@@end@@
7. End with the one fix that would gain the most marks.

**Still-open graded work:** give feedback only as far as the course's AI policy allows, and do not supply answers.
