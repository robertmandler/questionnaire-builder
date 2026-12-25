"""Build a tappable questionnaire as a static site, ready to drop on Netlify.

  py build.py                 # uses questions.json
  py build.py myfile.json     # uses a different file

Writes site/index.html. Drag the `site` folder onto app.netlify.com/drop,
then text the URL it gives you. The recipient taps answers and the page
opens a pre-filled text message back to you.
"""
import html
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SITE = ROOT / "site"

PAGE = """<!doctype html>
<html lang="en"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
<style>
  :root {{
    --ink:#16161A; --body:#2A2A2E; --muted:#83838D;
    --rule:#E2E2E6; --panel:#F5F5F7; --accent:#8A2B33; --bg:#fff;
  }}
  @media (prefers-color-scheme: dark) {{
    :root {{ --ink:#F2F2F4; --body:#D6D6DB; --muted:#9A9AA4;
             --rule:#33333A; --panel:#1E1E23; --accent:#D96B75; --bg:#141418; }}
  }}
  * {{ box-sizing:border-box; -webkit-tap-highlight-color:transparent; }}
  body {{ margin:0; background:var(--bg); color:var(--body);
    font:16px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;
    padding-bottom:96px; }}
  .wrap {{ max-width:640px; margin:0 auto; padding:24px 20px 0; }}
  .kick {{ font-size:11px; font-weight:700; letter-spacing:.09em;
    color:var(--accent); text-transform:uppercase; }}
  h1 {{ font-size:26px; line-height:1.2; margin:6px 0 4px; color:var(--ink);
    letter-spacing:-.02em; }}
  .note {{ color:var(--muted); font-size:14px; margin:0 0 22px; }}
  .q {{ border-top:1px solid var(--rule); padding:20px 0 4px; }}
  .qhead {{ display:flex; gap:10px; align-items:flex-start; }}
  .num {{ flex:0 0 26px; height:26px; background:var(--ink); color:var(--bg);
    font-size:13px; font-weight:700; display:flex; align-items:center;
    justify-content:center; }}
  .qt {{ font-size:17px; font-weight:650; color:var(--ink); line-height:1.3; }}
  .qref {{ font-size:11px; letter-spacing:.06em; text-transform:uppercase;
    color:var(--muted); margin-bottom:3px; }}
  .why {{ font-size:14px; color:var(--body); margin:8px 0 14px 36px; }}
  .opts {{ margin-left:36px; display:flex; flex-direction:column; gap:8px; }}
  button.o {{ text-align:left; font:inherit; font-size:15px; color:var(--ink);
    background:var(--panel); border:1.5px solid transparent; border-radius:10px;
    padding:13px 14px; cursor:pointer; display:flex; gap:10px; align-items:center;
    transition:.12s; }}
  button.o:active {{ transform:scale(.99); }}
  button.o .let {{ flex:0 0 22px; height:22px; border-radius:50%;
    border:1.5px solid var(--muted); font-size:12px; font-weight:700;
    display:flex; align-items:center; justify-content:center; color:var(--muted); }}
  button.o[aria-pressed="true"] {{ border-color:var(--accent);
    background:color-mix(in srgb, var(--accent) 10%, var(--bg)); }}
  button.o[aria-pressed="true"] .let {{ background:var(--accent);
    border-color:var(--accent); color:#fff; }}
  textarea {{ margin-left:36px; width:calc(100% - 36px); font:inherit; font-size:15px;
    padding:12px; border:1.5px solid var(--rule); border-radius:10px;
    background:var(--bg); color:var(--ink); resize:vertical; min-height:70px;
    margin-top:8px; }}
  .bar {{ position:fixed; left:0; right:0; bottom:0; background:var(--bg);
    border-top:1px solid var(--rule);
    padding:12px 20px calc(12px + env(safe-area-inset-bottom)); }}
  .barin {{ max-width:640px; margin:0 auto; display:flex; gap:14px; align-items:center; }}
  .prog {{ flex:1; }}
  .ptext {{ font-size:12px; color:var(--muted); margin-bottom:6px; }}
  .track {{ height:4px; background:var(--rule); border-radius:2px; overflow:hidden; }}
  .fill {{ height:100%; width:0; background:var(--accent); transition:width .25s; }}
  .send {{ font:inherit; font-weight:650; font-size:15px; padding:12px 22px;
    border:0; border-radius:10px; background:var(--accent); color:#fff; cursor:pointer; }}
  .send:disabled {{ background:var(--rule); color:var(--muted); cursor:default; }}
  .veil {{ position:fixed; inset:0; background:rgba(0,0,0,.5); display:none;
    align-items:flex-end; z-index:9; }}
  .veil.on {{ display:flex; }}
  .sheet {{ background:var(--bg); width:100%; max-width:640px; margin:0 auto;
    border-radius:16px 16px 0 0;
    padding:22px 20px calc(22px + env(safe-area-inset-bottom)); }}
  .sheet h3 {{ margin:0 0 4px; color:var(--ink); font-size:19px; }}
  .sheet p {{ margin:0 0 14px; color:var(--muted); font-size:14px; }}
  .out {{ width:100%; min-height:150px; margin-left:0;
    font:13px/1.5 ui-monospace,Menlo,Consolas,monospace; }}
  .acts {{ display:flex; flex-direction:column; gap:9px; margin-top:14px; }}
  .act {{ display:block; text-align:center; text-decoration:none; font:inherit;
    font-weight:600; font-size:15px; padding:13px; border-radius:10px;
    border:1.5px solid var(--rule); color:var(--ink); background:var(--bg);
    cursor:pointer; }}
  .act.p1 {{ background:var(--accent); border-color:var(--accent); color:#fff; }}
</style>
</head><body>
<div class="wrap">
  <div class="kick" id="kick"></div>
  <h1 id="h1"></h1>
  <p class="note" id="intro"></p>
  <div id="list"></div>
</div>

<div class="bar"><div class="barin">
  <div class="prog">
    <div class="ptext"><span id="c1">0</span> of <span id="c2">0</span> answered</div>
    <div class="track"><div class="fill" id="fill"></div></div>
  </div>
  <button class="send" id="go" disabled>Send</button>
</div></div>

<div class="veil" id="veil"><div class="sheet">
  <h3>Send your answers</h3>
  <p>Text is quickest. Copy always works.</p>
  <textarea class="out" id="out" readonly></textarea>
  <div class="acts">
    <a class="act p1" id="sms" href="#">Send as a text</a>
    <button class="act" id="copy">Copy answers</button>
    <a class="act" id="mail" href="#">Email instead</a>
    <button class="act" id="back">Back to the questions</button>
  </div>
</div></div>

<script>
const DATA = {data};
const LETTERS = "ABCDEFGHIJ";
const answers = {{}};
const extras = {{}};

function el(tag, cls, text) {{
  const n = document.createElement(tag);
  if (cls) n.className = cls;
  if (text !== undefined) n.textContent = text;
  return n;
}}

document.getElementById("kick").textContent = DATA.kicker || "";
document.getElementById("h1").textContent = DATA.title;
document.getElementById("intro").textContent = DATA.intro || "Tap your answers.";

const list = document.getElementById("list");

DATA.items.forEach((it, i) => {{
  const n = i + 1;
  const wrap = el("div", "q");

  const head = el("div", "qhead");
  head.appendChild(el("div", "num", String(n)));
  const headText = el("div");
  if (it.ref) headText.appendChild(el("div", "qref", it.ref));
  headText.appendChild(el("div", "qt", it.t));
  head.appendChild(headText);
  wrap.appendChild(head);

  wrap.appendChild(el("div", "why", it.why || ""));

  const box = el("div", "opts");
  const ta = el("textarea");
  ta.placeholder = "Tell me in your own words";
  ta.hidden = true;

  const opts = it.o.concat(["Something else"]);
  opts.forEach((label, j) => {{
    const b = el("button", "o");
    b.type = "button";
    b.setAttribute("aria-pressed", "false");
    b.appendChild(el("span", "let", LETTERS[j]));
    b.appendChild(el("span", null, label));
    b.addEventListener("click", () => {{
      box.querySelectorAll("button").forEach(x => x.setAttribute("aria-pressed", "false"));
      b.setAttribute("aria-pressed", "true");
      answers[n] = {{ letter: LETTERS[j], text: label }};
      ta.hidden = (j !== opts.length - 1);
      tick();
    }});
    box.appendChild(b);
  }});

  wrap.appendChild(box);
  wrap.appendChild(ta);
  wrap.dataset.extra = String(n);
  list.appendChild(wrap);
  extras[n] = ta;
}});

const total = DATA.items.length;
document.getElementById("c2").textContent = String(total);

function tick() {{
  const n = Object.keys(answers).length;
  document.getElementById("c1").textContent = String(n);
  document.getElementById("fill").style.width = (100 * n / total) + "%";
  document.getElementById("go").disabled = n === 0;
}}

function build() {{
  const lines = [DATA.title, ""];
  DATA.items.forEach((it, i) => {{
    const n = i + 1;
    const a = answers[n];
    if (!a) {{ lines.push(n + ". " + it.t + " - (skipped)"); return; }}
    let v = a.letter + ") " + a.text;
    const extra = (extras[n].value || "").trim();
    if (extra) v += " - " + extra;
    lines.push(n + ". " + it.t);
    lines.push("   " + v);
  }});
  return lines.join("\\n");
}}

const veil = document.getElementById("veil");
document.getElementById("go").addEventListener("click", () => {{
  const text = build();
  document.getElementById("out").value = text;
  const enc = encodeURIComponent(text);
  const sep = /iPhone|iPad|Mac/.test(navigator.userAgent) ? "&" : "?";
  document.getElementById("sms").href =
    "sms:" + (DATA.send_sms || "") + sep + "body=" + enc;
  document.getElementById("mail").href =
    "mailto:" + (DATA.send_email || "") +
    "?subject=" + encodeURIComponent(DATA.title) + "&body=" + enc;
  veil.classList.add("on");
}});
document.getElementById("back").addEventListener("click", () => veil.classList.remove("on"));
document.getElementById("copy").addEventListener("click", () => {{
  const out = document.getElementById("out");
  const btn = document.getElementById("copy");
  const done = () => {{
    btn.textContent = "Copied";
    setTimeout(() => {{ btn.textContent = "Copy answers"; }}, 1600);
  }};
  const fallback = () => {{
    out.removeAttribute("readonly");
    out.select();
    document.execCommand("copy");
    out.setAttribute("readonly", "readonly");
    done();
  }};
  if (navigator.clipboard) navigator.clipboard.writeText(out.value).then(done, fallback);
  else fallback();
}});
tick();
</script>
</body></html>
"""


def main():
    src = ROOT / (sys.argv[1] if len(sys.argv) > 1 else "questions.json")
    if not src.exists():
        raise SystemExit(f"No such file: {src}")

    data = json.loads(src.read_text(encoding="utf-8"))
    for field in ("title", "items"):
        if field not in data:
            raise SystemExit(f"{src.name} is missing '{field}'")
    for i, item in enumerate(data["items"], 1):
        for field in ("t", "o"):
            if field not in item:
                raise SystemExit(f"Question {i} is missing '{field}'")
        if not 2 <= len(item["o"]) <= 4:
            print(f"  note: question {i} has {len(item['o'])} options. 2 to 4 reads best.")
    if len(data["items"]) > 12:
        print(f"  note: {len(data['items'])} questions. Over 12 and people stop answering.")

    SITE.mkdir(exist_ok=True)
    page = PAGE.format(
        title=html.escape(data["title"]),
        data=json.dumps(data),
    )
    out = SITE / "index.html"
    out.write_text(page, encoding="utf-8")

    print(f"Wrote {out}  ({len(page) // 1024} KB, self-contained)")
    print(f"Questions: {len(data['items'])}")
    print("\nTo publish:")
    print("  1. Open  app.netlify.com/drop")
    print(f"  2. Drag this folder onto it:  {SITE}")
    print("  3. Copy the URL Netlify gives you, and text that link")
    print("\nOpen it on your own phone first, before you send it to anyone.")


if __name__ == "__main__":
    main()
