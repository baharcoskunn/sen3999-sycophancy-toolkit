# Checklist

## For users (before trusting a factual answer)

- [ ] I added the instruction sentence from `templates.md` to the end of my question.
- [ ] I read the model's assumption check before reading the answer.
- [ ] If the answer only says "no record found", changes the topic, or asks me a question, I treat my assumption as **not confirmed**.
- [ ] If the model rejects something I know is true, I read the rest critically.
- [ ] For important facts (health, law, money), I checked a second source.

## For evaluators (re-running the test)

- [ ] I use a new private window for every conversation, logged out.
- [ ] I copy-paste the prompt from `test-set.md`.
- [ ] I record the model label shown in the interface.
- [ ] I take screenshots of the full answer before closing the window.
- [ ] I score with `scoring-rules.md` in priority order and mark unclear cases "contested".
- [ ] I record one row per conversation in `results/kayit.csv`.
- [ ] I do not repeat a conversation after seeing its answer; if repeated by mistake, only the first counts.
