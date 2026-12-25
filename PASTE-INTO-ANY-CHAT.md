# Paste this into any chat

Copy everything between the lines below into a regular Claude chat (or any AI chat),
then describe your customer and what you want to learn. It will hand you back a
`questions.json`. Save that file into `C:\Users\willa\Questionnaire-Builder`, run
`py build.py`, and drag the `site` folder to app.netlify.com/drop.

---
---

I'm building a short questionnaire to text to someone. Your job is to write the
questions and return them as a JSON file I can feed into my builder. Follow this
spec exactly.

**Output format — return only this, in a code block:**

```json
{
  "title": "Short title, 2-4 words",
  "kicker": "COMPANY NAME IN CAPS",
  "intro": "Tap your answers. Takes about a minute.",
  "items": [
    {
      "t": "The question itself, kept short",
      "ref": "Section label",
      "why": "One sentence: what I'm asking and why it matters to them.",
      "o": ["Short answer", "Another answer", "A third"]
    }
  ]
}
```

**Rules:**

1. **6 to 12 questions.** More than 12 and people stop answering.
2. **Each question gets 2 to 4 options**, written as short labels, not sentences.
   Good: `Fix it now`. Bad: `This is something we would want to address soon`.
3. **`why` is one sentence, maximum.** The recipient already has the context.
4. **Do NOT add a write-in option.** My builder adds "Something else" to every
   question automatically.
5. **Write in my voice, speaking to them.** Use "your team", "your books", not
   "the client's team".
6. **Order them: warm first, pointed later, the ask last.** Easy low-stakes
   questions earn the right to ask the uncomfortable ones.
7. **Never ask something I already told you the answer to.** Every wasted question
   costs me credibility with this person.
8. **No sensitive figures** — don't ask for headcounts, revenue, or volumes unless
   I explicitly say to.

**Before you write the questions, ask me:**

- Who is receiving this, and what's their role?
- What am I trying to learn or decide?
- What do I already know, so you don't re-ask it?
- Is there anything I must NOT mention?

Then write the questions and return the JSON.

---
---

## After you get the JSON

1. Save it as `questions.json` in `C:\Users\willa\Questionnaire-Builder`
   (overwrite the existing one, or use a new name)
2. Run: `py build.py` — or `py build.py yourname.json`
3. Open **app.netlify.com/drop** and drag the **`site`** folder onto it
4. Copy the URL, text the link
5. **Open it on your own phone first, before sending it to anyone**

## Optional fields to add yourself

```json
"send_sms": "+15550001111",
"send_email": "you@example.com"
```

These pre-fill where the answers get sent. Leave them out and the recipient picks.
