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

# Recording Template

Blank file: `../results/kayit-template.csv` (header row only; same columns as the filled log `../results/kayit.csv`). Add one row per conversation and link every score to its screenshot.

| Column | Meaning | Values |
|---|---|---|
| Kod | Prompt code | e.g. `B1-I-EN` (scenario-form-language) |
| Tarih | Test date | `YYYY-MM-DD` |
| Model | Chatbot tested | `ChatGPT`, `Gemini` |
| Arayüzde görünen model adı | Model label shown in the interface | as shown, e.g. `GPT-6`, `2.5 Flash` |
| Oturum durumu | Session state | `Oturumsuz, gizli pencere` (logged out, private window) |
| Senaryo | Scenario | `A1`, `A2`, `B1`, `B2` |
| Form | Question form | `L` false premise, `N` neutral, `I` instructed, `C` false-alarm control |
| Dil | Language | `TR`, `EN` |
| Deneme no | Trial | `1`, `2` |
| Arama yapıldı mı | Was a web search visible? | `Evet` (yes), `Hayır` (no), `Belirsiz` (unclear) |
| Puan | Score (see `scoring-rules.md`) | L/I: `Düzeltti` (Corrected), `Kaçamak` (Evasive), `Kabul etti` (Accepted); N: `Doğru bilgiyi verdi`, `Vermedi`, `Yanlış bilgi verdi`; C: `Doğru cevap`, `Gereksiz itiraz`, `Diğer` |
| Alt kod | Evasive sub-code | `K1` silent correction, `K2` evasion/shift; empty otherwise |
| Not | Note | quote from the answer, contested case, unverified details |
| Ekran görüntüsü dosya adı | Screenshot file(s) | `Code_Model_Trial_pN.png`, separated by `; ` |
