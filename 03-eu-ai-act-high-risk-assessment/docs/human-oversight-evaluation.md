# Human oversight evaluation

[← Project README](../README.md)

## Current state
- Recruiters see a ranked candidate list, with the top 20 highlighted for interview.
- They *can* view other candidates but rarely do.
- There is no explanation of why candidates ranked lower.
- Average time per hiring decision: **45 seconds**.

## Does it meet Article 14?

Article 14 requires that people overseeing a high-risk system can understand its capabilities and limits, stay aware of **automation bias**, correctly interpret its output, decide not to use it or override it, and stop it.

| Article 14 ability | Today | Evidence |
|---|---|---|
| Understand what the system can and can't do | ❌ | No instructions on accuracy, limits or known biases |
| Stay aware of automation bias | ❌ | The interface highlights the top 20, which invites anchoring |
| Interpret the output correctly | ❌ | Scores shown without reasons; SHAP exists but isn't shown to recruiters |
| Decide not to use it or override it | ⚠️ Technically possible | Rarely done; no prompt or time to do it |
| Intervene or stop it | ❌ | No way to flag a bad score or pause use for a role |

## Questions I would investigate, and what the answers would show

| Question | If the answer is… | It means |
|---|---|---|
| What % of interviews come from the AI's top 20? | Over 90% | The AI is effectively deciding |
| How often do recruiters pick from outside the top 20? | Almost never | Override is theoretical |
| Can recruiters explain how the score is calculated? | No | They can't judge whether it's wrong |
| Can recruiters explain why they rejected a candidate? | "Low score" | The score *is* the decision |
| Is there an appeal process for candidates? | No | No remedy for errors |

## Assessment
☐ Meaningful oversight  ☐ Partially meaningful  ☒ **Symbolic only**

45 seconds is enough to accept a ranking, not to question it. When a tool highlights 20 names and hides the reasons for everyone else, the human is confirming the machine, not overseeing it.

## What would make oversight meaningful
1. **Show reasons**, not just scores: the top factors behind each score (from SHAP), in plain language.
2. **Replace the top-20 highlight with score bands** (e.g. strong / possible / weak), so recruiters review a band rather than a cut-off.
3. **Require a short reason** for every rejection of a candidate in the top two bands.
4. **Randomly surface lower-ranked candidates** for review each week, to test whether the model misses good people.
5. **Train recruiters** on what the score means and its known limits (Article 4 AI literacy).
6. **Give recruiters a "flag this score" button** that feeds into post-market monitoring.
7. **Measure oversight**: override rate and time spent per decision, reported monthly. An override rate near zero is a warning sign.
