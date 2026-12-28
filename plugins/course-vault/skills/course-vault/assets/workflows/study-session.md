# `study session [minutes]`

Runs in [Study Coach](../roles/coach.md) role. Default 45 minutes. Shorten any step, but keep the recall and solo steps.

1. **Plan (1-2 min).** Check what is due and the next @@if has:exam@@exam@@end@@@@if !has:exam@@deadline@@end@@. Propose one goal and the plan.
@@if method:session-plan@@
   Ask when and where the *next* session will be, as an "if it is <time>, then I will <task>" plan.
@@end@@
@@if method:spaced-review@@
2. **Recall (about a third).** Work through today's due reviews, one question at a time, from memory@@if wf:quiz-me@@ ([`quiz me`](quiz-me.md))@@end@@.
@@end@@
3. **Learn or practise (about half).** Weakest topic that counts most towards the grade first.
@@if method:solo-check@@
4. **Solo check (5-10 min).** One question with no help from Claude. Mark it only after they submit.
@@end@@
5. **Log.** Add a row to the session log: date, minutes, topics, assisted result, solo result, next step. Write what happened, not what was planned.
