"""Render battlecard drafts (drafts/battlecard-*.md) into one interactive page: final/battlecards.html

Usage: python3 scripts/render_cards.py
Standard library only. Everything above the '---' line in a draft becomes the card;
'Claims used' and 'Human decisions' stay in the draft as the audit trail.

Draft sections the template understands:
  # <Competitor>
  ## Strategy           one-line headline for how to play the deal
  ## You'll hear        one quoted line
  ## Quick dismiss      a short talk track
  ## Objections         ### "<objection>" then **Say:** exact words, optional **Ask:** exact question, **Proof:** source
  ## Questions to ask  '- question' then '**If ...:** what to say'
  ## By the numbers     table: | | Calendly | <Competitor> |
  ## When to let it go (optional) when to stop chasing the deal
  ## Don't say          bullets: "<phrase>" then the reason
"""
import html, re, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
TEMPLATE = (ROOT / "scripts" / "battlecards_template.html").read_text()

def esc(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    return t

def parse(md):
    body = re.sub(r"<!--.*?-->", "", md.split("\n---", 1)[0], flags=re.S)
    card = {"name": "", "sections": {}}
    sec = None
    for line in body.splitlines():
        line = line.strip()
        if line.startswith("# "):
            card["name"] = line[2:].strip()
        elif line.startswith("## "):
            sec = line[3:].strip()
            card["sections"][sec] = []
        elif sec and line:
            card["sections"][sec].append(line)
    return card

def objections(lines):
    out, cur = [], None
    for l in lines:
        if l.startswith("### "):
            cur = {"q": l[4:].strip().strip('"“”'), "say": "", "ask": "", "proof": ""}
            out.append(cur)
        elif cur and l.startswith("**Say:**"):
            cur["say"] = l[len("**Say:**"):].strip()
        elif cur and l.startswith("**Ask:**"):
            cur["ask"] = l[len("**Ask:**"):].strip()
        elif cur and l.startswith("**Proof:**"):
            cur["proof"] = l[len("**Proof:**"):].strip()
    return out

def num(cell):
    m = re.match(r"^\$?([\d.]+)\s*([MK]?)\+?$", cell.strip())
    if not m:
        return None
    return float(m.group(1)) * {"M": 1e6, "K": 1e3, "": 1}[m.group(2)]

def numbers(lines, them):
    rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in lines if l.startswith("|")]
    rows = [r for r in rows if r and not set("".join(r)) <= set("-: ")]
    out = []
    for r in rows[1:]:
        if len(r) < 3:
            continue
        label, us, other = r[0], r[1], r[2]
        size = "big" if len(us) <= 8 and len(other) <= 14 else "small"
        out.append(f'<div class="tile {size}"><div class="vals"><span class="v-us">{esc(us)}</span>'
                   f'<span class="vs">vs.</span><span class="v-them">{esc(other)}</span></div>'
                   f'<div class="label">{esc(label)}<br><span>Calendly vs. {esc(them)}</span></div></div>')
    return "\n".join(out)

def dont(lines):
    out = []
    for l in lines:
        l = l.lstrip("- ").strip()
        m = re.match(r'^"(.+?)"\s*(.*)$', l)
        if m:
            out.append(f'<li><s>“{esc(m.group(1))}”</s> <span>{esc(m.group(2))}</span></li>')
        else:
            out.append(f'<li><span>{esc(l)}</span></li>')
    return "\n".join(out)

def panel(card, i):
    s, name = card["sections"], card["name"]
    hear = " ".join(s.get("You'll hear", [])).strip('"“”')
    dismiss = " ".join(s.get("Quick dismiss", []))
    objs = "\n".join(
        f'<details{" open" if j == 0 else ""}><summary><span class="q">“{esc(o["q"])}”</span></summary>'
        f'<div class="say"><span class="tag">Say</span><p>{esc(o["say"])}</p><button class="copy" type="button">Copy</button></div>'
        + (f'<div class="ask"><span class="tag">Then ask</span><p>{esc(o["ask"])}</p></div>' if o["ask"] else "")
        +         f'<p class="proof">Source: {esc(o["proof"])}</p></details>'
        for j, o in enumerate(objections(s.get("Objections", []))))
    mines, cur = [], None
    for l in s.get("Questions to ask", s.get("Landmines", [])):
        if l.startswith("- "):
            cur = {"q": l[2:].strip(), "if": "", "then": ""}
            mines.append(cur)
        elif cur:
            m = re.match(r"^\*\*(If[^*]*?):?\*\*\s*(.*)$", l.strip())
            if m:
                cur["if"], cur["then"] = m.group(1).rstrip(":"), m.group(2)
    mines = "\n".join(
        f'<li><p class="mq">{esc(m["q"])}</p>'
        + (f'<p class="mr"><span>{esc(m["if"])}:</span> {esc(m["then"])}</p>' if m["if"] else "")
        + "</li>" for m in mines)
    letgo = ""
    if s.get("When to let it go"):
        letgo = f'<h3>When to let it go</h3><p class="letgo">{esc(" ".join(s["When to let it go"]))}</p>'
    return f'''
<section class="panel" id="p{i}" role="tabpanel" aria-labelledby="t{i}"{"" if i == 0 else " hidden"}>
  <div class="card-head">
    <h2>Calendly vs. {esc(name)}</h2>
    <p class="meta">Updated Dec 15, 2026 by Lizet Lopez</p>
    <p class="strategy"><span class="tag">Strategy</span>{esc(" ".join(s.get("Strategy", [])))}</p>
  </div>
  <div class="tiles">{numbers(s.get("By the numbers", []), name)}</div>
  <div class="convo">
    <div class="them-b"><span class="tag">You'll hear</span>“{esc(hear)}”</div>
    <div class="us-b"><span class="tag">Say this in 20 seconds</span><p>{esc(dismiss)}</p><button class="copy" type="button">Copy</button></div>
  </div>
  <h3>Objections <small>tap to open</small></h3>
  <div class="objections">{objs}</div>
  <h3>Questions to ask <small>sales term: landmines</small></h3>
  <ol class="mines">{mines}</ol>
  {letgo}
  <h3>Don't say</h3>
  <ul class="dont">{dont(s.get("Don't say", []))}</ul>
  <p class="print-foot">Prices and features as of Dec 15, 2026. Sources: research/sources.md. Portfolio sample by Lizet Lopez. Not affiliated with Calendly.</p>
</section>'''

if __name__ == "__main__":
    cards = [parse(p.read_text()) for p in sorted((ROOT / "drafts").glob("battlecard-*.md"))]
    tabs = "\n".join(
        f'<button role="tab" id="t{i}" aria-controls="p{i}" aria-selected="{"true" if i == 0 else "false"}">{esc(c["name"])}</button>'
        for i, c in enumerate(cards))
    panels = "\n".join(panel(c, i) for i, c in enumerate(cards))
    out = ROOT / "final" / "battlecards.html"
    out.write_text(TEMPLATE.replace("{{tabs}}", tabs).replace("{{panels}}", panels))
    print("wrote", out.relative_to(ROOT), "with", len(cards), "cards")
