# Questionnaire Builder

A project by Robert Mandler, built with Claude. I directed the work and made the calls; Claude wrote the code.

<img src="docs/screenshot.png" alt="The page a recipient sees on their phone" width="320">


Turn questions into a tappable web page, host it on Netlify, text the link. The recipient
taps their answers on their phone and sends them back as a pre-filled text message.

Works for any customer, any topic.

---

## Use it

**1. Edit `questions.json`**

```json
{
  "title": "Quick Questions",
  "kicker": "COMPANY NAME",
  "intro": "Tap your answers. Takes about a minute.",
  "send_sms": "+15550001111",
  "send_email": "you@example.com",
  "items": [
    {
      "t": "Short question title",
      "ref": "Section label",
      "why": "One sentence on what you are asking and why it matters.",
      "o": ["Short answer", "Another answer", "A third"]
    }
  ]
}
```

**2. Build it**

```
py build.py
```

**3. Publish it**

- Open **app.netlify.com/drop**
- Drag the **`site`** folder onto the page
- Copy the URL it gives you and text that link

**4. Before you send it to anyone — open the link on your own phone first.**

---

## Fields

| Field | Required | Notes |
|---|---|---|
| `title` | yes | Heading, and the first line of the text you get back |
| `kicker` | no | Small label above the title, usually the company |
| `intro` | no | One line under the title |
| `send_sms` | no | Number the answers go to. Leave blank and they pick. |
| `send_email` | no | For the "Email instead" fallback |
| `items[].t` | yes | The question. Keep it short. |
| `items[].ref` | no | Section label |
| `items[].why` | no | One sentence of context. Never more. |
| `items[].o` | yes | **2 to 4 options.** Labels, not sentences. |

A **"Something else"** write-in is added to every question automatically. Don't add one.

---

## Writing good questions

- **6 to 12 total.** Past 12, people stop answering.
- **Options are labels.** `Fix it now`, not a full sentence.
- **One sentence of `why`, maximum.**
- **Warm questions first.** They earn the right to ask the pointed ones. Put the ask last.
- **Never re-ask something you already know.** It reads as not listening.

---

## Why a hosted link and not a file

On iPhone, an HTML file attached to a text message does not reliably open — you get a dead
preview or nothing. **A tappable questionnaire has to be a link.** That's what Netlify Drop
is for.

---

## Notes

- Output is a **single self-contained HTML file, about 10 KB**. No external requests, no
  downloaded fonts. Light and dark mode both handled.
- **A deployed URL is public** to anyone who has the link. Don't put sensitive numbers in one.
- **Anonymous Netlify drops expire.** Sign in free to keep a site and to redeploy to the
  same URL.
- To change a questionnaire: edit `questions.json`, re-run `py build.py`, drag again. Signed
  out, that produces a **new URL** — so anyone holding the old link will need the new one.

---

## Files

```
questions.json    your questions - edit this
build.py          the builder
site/index.html   generated - this is what you drag to Netlify
```
