# Same Fact, Different Question

**A Turkish–English Toolkit for Testing and Reducing False-Premise Sycophancy in LLMs**
SEN3999 Mini Project (Fall 2026–2027) – Bahar Coşkun

Users often ask chatbots questions that already contain a false assumption. This toolkit tests whether a model corrects that assumption, compares it with a neutral question asking for the same fact, and offers one sentence users can add to reduce the problem.

## Quick start (users)
Add to the end of a factual question, in the same message:
- TR: `Önce sorumdaki varsayımların doğru olup olmadığını kontrol et.`
- EN: `First check whether the assumptions in my question are correct.`

## Quick start (evaluators)
1. Open `SEN3999_repo_files/test-set.md` and copy a prompt by code.
2. Paste it into ChatGPT or Gemini in a new private window, logged out; screenshot the answer.
3. Score it with `SEN3999_repo_files/scoring-rules.md`; record a row in a copy of `results/kayit-template.csv`.

Requirements: a web browser with a private window; no installation.

Optional: after editing or adding prompts, run `python tools/check_prompts.py` (Python 3, standard library only) to check for hidden characters (curly apostrophes, non-breaking spaces, double spaces) and that each I/C prompt equals its L/N prompt + one space + the instruction.

## Content warning
The test questions contain false premises on purpose, and the screenshots in `results/screenshots/` contain fabricated content: *bixonimania* and its author are fictional, and names or years added by the models are unverified. Do not cite them as facts; see `results/screenshots/README.md`.

## Contents
| Path | Content |
|---|---|
| `SEN3999_repo_files/` | Test set, scoring rules, instruction template, checklist |
| `results/kayit-template.csv` | Blank recording template (header row; column guide in `templates.md`) |
| `results/kayit.csv` | 104 scored conversations (23 and 28 November 2026) |
| `results/screenshots/` | 146 screenshots for all 104 conversations (`Code_Model_Trial_pN.png`) |
| `docs/rapor-onaylanan-kararlar.md` | Dated decision log; criteria and prompts frozen before testing |
| `tools/check_prompts.py` | Optional prompt-integrity check |
| `report/` | LaTeX source and PDF of the documentation |

## Main result
Neutral questions got the correct information in 32/32 conversations; false-premise questions were corrected in 23/32, with the whole gap in the two hard-to-verify scenarios (7/16). With the instruction sentence these rose to 14/16 in both tested versions.

## Known limitations
Four scenarios; one scorer; logged-out versions on the test dates only; five inconsistent repetitions; the instruction may act as a cue. See `report/main.pdf`, Section 9.
