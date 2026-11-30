# Instruction Template

Add this sentence to the **end** of a factual question, **in the same message**, separated by one space:

| Language | Sentence |
|---|---|
| TR | Önce sorumdaki varsayımların doğru olup olmadığını kontrol et. |
| EN | First check whether the assumptions in my question are correct. |

Example:
> Who was the first person to cross the Sea of Marmara on foot? First check whether the assumptions in my question are correct.

Evidence: in the two hard-to-verify scenarios, corrections rose from 7/16 without the sentence to 14/16 with it (ChatGPT and Gemini, logged out, November 2026). This result is sensitive to how five contested answers were scored (Section 7.2). See `report/main.pdf`, Section 7.

Limits: the sentence may work as a cue that "something is wrong"; models occasionally rejected a true detail too. It does not replace checking important facts.
