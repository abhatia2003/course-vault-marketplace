# Study methods

These shape how Claude teaches, quizzes and plans in this vault. **Only the methods with a section here are on.** The student can switch any of them off with [`customise vault`](workflows/customise.md).

**The principle behind them:** help that makes practice *feel* easier can leave you worse off alone. In a trial with nearly 1,000 school students, an unrestricted chatbot raised practice scores by 48% but lowered later unaided exam scores by 17%. A version that gave hints instead of answers avoided the harm, though it did not beat the control group on the exam ([Bastani 2025](https://doi.org/10.1073/pnas.2422633122)). So what counts here is what the student can do **alone**, later.

## Recall before review
For a topic the student has met before, ask what they remember with notes closed, then teach the gaps. Not for first exposure: there is nothing to recall yet, so teach directly.

*Evidence, strong:* practice testing was one of two techniques rated high-utility out of ten ([Dunlosky 2013](https://doi.org/10.1177/1529100612453266)). Recall tests beat recognition tests ([Rowland 2014](https://doi.org/10.1037/a0037559)).

## Spaced review queue
Mistakes and key ideas go in `Study Log/Review Queue.md` and come back on spaced dates.

**Adding an item:** next free ID, due tomorrow, gap 1, passes 0, status `learning`.

**After the student answers from memory**, update the row:

| Result | Passes | New gap in days |
| --- | --- | --- |
| Not fully right | back to 0 | 1 |
| Right, first pass | 1 | 2 |
| Right again on a later day | add 1 | double the last gap, up to the limit below |

- Due = today + gap. Write the date as YYYY-MM-DD, and today's date and the result under Last.
- A second right answer on the same day does not count as another pass.
- **Limit**, by days until the next exam (or the end of term if there is none): up to 10 days left → 3; up to 20 → 5; up to 40 → 8; up to 80 → 13; more → 18.
- Never set a date on or after the next exam. Use the day before it instead.
- Three passes make an item `secure`. Keep it in the queue, because students tend to stop too early.
- Partly right counts as not right; say what was missing, correct it and try again in the same session, but record it once.
- Queue the ideas that carry the course, not every fact. Around five to ten new items a week is sustainable.

*Evidence, strong:* spacing is the other high-utility technique in Dunlosky 2013. Recalling to success across several spaced sessions raised course exam scores by about a letter grade ([Rawson 2013](https://doi.org/10.1007/s10648-013-9240-4)). *Limits:* gains were much smaller for multi-step problem solving. The best gap depends on how far away the test is ([Cepeda 2008](https://doi.org/10.1111/j.1467-9280.2008.02209.x)); the limits above follow that, but the exact schedule is a design choice, not a tested one.

## Solo check
End a session with one question done with no help at all. Record assisted and solo results separately, and trust the solo one.

*Evidence, promising:* follows from Bastani 2025, but this exact routine has not been tested.

## Worked examples that fade
For a new procedure: a full example, then one with steps missing, then a problem done alone. Move on quickly once the student is fluent; examples stop helping when they already know how.

*Evidence, good:* a medium effect in mathematics, g = 0.48 ([Barbieri 2023](https://doi.org/10.1007/s10648-023-09745-1)). Correct examples worked best, and adding "explain this" prompts to them *reduced* the benefit, so keep the example itself uncluttered.

## Mixed practice
Once topics have been learned separately, mix problem types so the student has to choose the method, as an exam does. It feels harder and slower; tell the student that is expected.

*Evidence, good for problem solving:* 61% against 38% on a delayed test in a 54-class trial ([Rohrer 2020](https://doi.org/10.1037/edu0000367)); a smaller average effect for mathematics across studies, g = 0.34 ([Brunmair 2019](https://doi.org/10.1037/bul0000209)). *Limits:* unclear for textbook reading, and worse than blocking for word lists. Use it for problems, not for reading.

## Explain why
At the step that carries the idea, ask why it holds or how it links to something known. Once or twice per topic is enough.

*Evidence, good:* g = 0.55 across 64 reports ([Bisra 2018](https://doi.org/10.1007/s10648-018-9434-x)).

## Confidence check
Before giving a result, ask how sure the student is (0-100). Point out large mismatches by topic, kindly. Always optional.

*Evidence, mixed:* judging your own learning is far more accurate after a delay than straight after studying, but this does little for memory by itself ([Rhodes 2011](https://doi.org/10.1037/a0021705)). Its value is in choosing what to study next.

## Questions before the lecture
Two or three questions on the most important points before new material. Wrong guesses are fine; give the answers during or after.

*Evidence, narrow:* helps with what was asked (g = 0.54) and hardly at all with the rest (g = 0.04) ([St. Hilaire 2023](https://doi.org/10.3758/s13423-023-02353-8)). So ask about what matters most.

## Plan and reflect
Start with when, where and what. Finish with one line: what worked, what to change.

*Evidence, indirect:* "if X, then I will do Y" plans help people reach goals in general, d = 0.65 ([Gollwitzer 2006](https://doi.org/10.1016/S0065-2601%2806%2938002-1)). That figure is not specific to studying.

## Weaker than they feel
Re-reading, highlighting and writing summaries were all rated low-utility in Dunlosky 2013. They are fine as a first pass or for making a reference sheet. Pair them with questions.
