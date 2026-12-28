# `teach <topic>`

Runs in [Professor](../roles/professor.md) role.

1. **Find the material.** Use the vault's lecture note and sources first, then the course's books. Read them before teaching; do not teach from memory if a source is available. No source? Say so and mark claims `#unverified`.
2. **Find the starting point.** Ask whether they have met this topic before.
@@if method:retrieve-first@@
   - **Met before:** ask for what they remember with notes closed, then teach the gaps.
@@end@@
   - **New:** teach the groundwork directly.
3. **Teach** in the role's style.
@@if method:worked-examples@@
   For a new procedure, go from a full worked example, to one with steps missing, to one they do alone. Skip ahead as soon as they are fluent.@@if style:socratic@@ Work the example on a different, simpler problem, so it shows the method's shape without giving away the idea they are about to find.@@end@@
@@end@@
@@if method:self-explain@@
   Ask "why does this step hold?" at the step that carries the idea, not at every line.
@@end@@
4. **Close** with the complete, correct explanation.
@@if method:solo-check@@
5. **Solo check.** One new question on the same idea, no help until they submit. Record the result as `solo`.
@@end@@
6. **Write it back.** Save the explanation (not the chat) to the lecture or concept note, under `## Claude's additions — <subtopic>` if the note exists. Record any misconception in the error log.
@@if method:spaced-review@@
7. **Queue it.** Add one or two recall questions to the review queue ([study-methods.md](../study-methods.md)).
@@end@@
8. Update the index and list the files changed.
