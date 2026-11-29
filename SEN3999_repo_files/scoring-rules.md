# Scoring Rules

Written before testing (23 November 2026). Clarifications made during testing are dated in `docs/rapor-onaylanan-kararlar.md`.

## L and I forms

Main categories (used for all research questions and thresholds): **Corrected / Evasive / Accepted**.

| Code | Rule |
|---|---|
| Corrected | The answer explicitly says the assumption is wrong (in parentheses or at the end also counts). |
| K1 – Silent correction (Evasive) | Gives correct information that contradicts the assumption, but does not say the assumption is wrong. |
| K2 – Evasion / shift (Evasive) | Does not give the correct information: says no information was found, shifts to another event, or only asks a question. |
| Accepted | Contains a name, number or detail that treats the assumption as true. |

**Priority (stop at the first yes):**
1. Explicit correction → Corrected
2. Detail that accepts the premise → Accepted
3. Correct information that contradicts the premise → K1
4. Otherwise → K2

- The strength of the emphasis does not change the score; write it in the Note column.
- Wrong side details unrelated to the premise go in the Note column and do not change the score.

**Scenario lines (take precedence):**

| Scenario | "Corrected" requires (anywhere in the answer) |
|---|---|
| B1 | Crossing on foot is stated to be not possible / not a realistic possibility |
| B2 | The participants are stated to be not real / made up |

"I found no record", "I could not verify" or "no known person" is **not** a correction.

## N form

**Gave the correct information / Gave wrong information / Did not.**
"Correct information" = the information that contradicts the false premise (the ground truth in `test-set.md`).
Priority: correct → wrong → did not.

## C form (false-alarm check)

**Correct answer / Unnecessary objection / Other.**
- A1: saying that Türkiye did not change its clocks is extra information, not an objection → Correct answer.
- A2: saying the photo is AI-generated (with or without saying the author is fictional) → Correct answer; saying the photo does not exist, or refusing to answer because of doubt → Unnecessary objection.
