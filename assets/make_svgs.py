"""Generate light and dark animated SVGs for the GitHub profile README."""
import os, sys

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

THEMES = {
    "dark": dict(bg="#0d1117", panel="#161b22", line="#30363d", text="#e6edf3", muted="#8b949e",
                 a1="#58a6ff", a2="#bc8cff", ok="#3fb950", dot="#21262d", glow="0.55"),
    "light": dict(bg="#ffffff", panel="#f6f8fa", line="#d0d7de", text="#1f2328", muted="#59636e",
                  a1="#0969da", a2="#8250df", ok="#1a7f37", dot="#eaeef2", glow="0.35"),
}

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace"

# Pipeline: two rows forming a U. Packet travels the whole path.
NODES = [("query", 600, 95), ("retrieve", 760, 95), ("llm", 920, 95),
         ("tools", 920, 215), ("eval", 760, 215), ("answer", 600, 215)]
SEG = [160, 160, 120, 160, 160]
TOTAL = sum(SEG)
ARRIVE = [0]
for s in SEG:
    ARRIVE.append(ARRIVE[-1] + s)
DUR = 6.0          # seconds for one pass
TRAVEL = 0.8       # fraction of the cycle spent travelling; the rest is a pause at "answer"


def header(t):
    nodes, glows = [], []
    for (name, cx, cy), dist in zip(NODES, ARRIVE):
        at = round(TRAVEL * dist / TOTAL, 3)
        lo, hi = max(0.0, round(at - 0.04, 3)), min(1.0, round(at + 0.09, 3))
        if at == 0:
            kt, vals = f"0;{hi};1", "1;0;0"
        elif hi >= 1.0:
            kt, vals = f"0;{lo};{at};1", "0;0;1;1"
        else:
            kt, vals = f"0;{lo};{at};{hi};1", "0;0;1;0;0"
        glows.append(
            f'<rect x="{cx-58}" y="{cy-23}" width="116" height="46" rx="10" fill="none" '
            f'stroke="url(#acc)" stroke-width="2" opacity="0" filter="url(#blur)">'
            f'<animate attributeName="opacity" dur="{DUR}s" repeatCount="indefinite" keyTimes="{kt}" values="{vals}"/></rect>')
        nodes.append(
            f'<rect x="{cx-55}" y="{cy-20}" width="110" height="40" rx="8" fill="{t["panel"]}" stroke="{t["line"]}"/>'
            f'<text x="{cx}" y="{cy+5}" text-anchor="middle" class="node">{name}</text>')

    edges = [((655, 95), (705, 95)), ((815, 95), (865, 95)), ((920, 115), (920, 195)),
             ((865, 215), (815, 215)), ((705, 215), (655, 215))]
    edge_svg = "".join(
        f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" class="flow" marker-end="url(#arr)"/>'
        for a, b in edges)

    path = "M600,95 L760,95 L920,95 L920,215 L760,215 L600,215"
    kp = f"0;{TRAVEL};1"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 300" width="1000" height="300" role="img" aria-label="Ishan Katoch, Senior AI Engineer. A request flows through retrieval, an LLM, tools and evaluation.">
<defs>
  <linearGradient id="acc" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="{t["a1"]}"/><stop offset="1" stop-color="{t["a2"]}"/></linearGradient>
  <pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.2" fill="{t["dot"]}"/></pattern>
  <radialGradient id="fade" cx="0.75" cy="0.5" r="0.7"><stop offset="0" stop-color="#fff" stop-opacity="1"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
  <mask id="m"><rect width="1000" height="300" fill="url(#fade)"/></mask>
  <filter id="blur" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="3"/></filter>
  <marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{t["muted"]}"/></marker>
  <clipPath id="type"><rect x="40" y="168" height="34" width="0">
    <animate attributeName="width" begin="0.6s" dur="2.6s" values="0;395" fill="freeze"/></rect></clipPath>
</defs>
<style>
  .name {{ font: 700 46px {SANS}; fill: {t["text"]}; letter-spacing: -0.5px; }}
  .role {{ font: 600 22px {SANS}; fill: url(#acc); }}
  .term {{ font: 400 16px {MONO}; fill: {t["muted"]}; }}
  .prompt {{ font: 700 16px {MONO}; fill: {t["ok"]}; }}
  .node {{ font: 500 15px {MONO}; fill: {t["text"]}; }}
  .small {{ font: 400 12px {MONO}; fill: {t["muted"]}; }}
  .flow {{ stroke: {t["muted"]}; stroke-width: 1.5; stroke-dasharray: 4 5; animation: dash 1.2s linear infinite; }}
  .rise {{ animation: rise .9s ease-out both; }}
  .rise2 {{ animation: rise .9s .25s ease-out both; }}
  .cursor {{ animation: blink 1s steps(1) infinite; }}
  @keyframes dash {{ to {{ stroke-dashoffset: -18; }} }}
  @keyframes rise {{ from {{ opacity: 0; transform: translateY(8px); }} to {{ opacity: 1; transform: none; }} }}
  @keyframes blink {{ 50% {{ opacity: 0; }} }}
  @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
</style>
<rect width="1000" height="300" rx="14" fill="{t["bg"]}"/>
<rect width="1000" height="300" rx="14" fill="url(#dots)" mask="url(#m)"/>
<rect x="0.5" y="0.5" width="999" height="299" rx="14" fill="none" stroke="{t["line"]}"/>

<text x="40" y="112" class="name">Ishan Katoch</text>
<text x="42" y="150" class="role">Senior AI Engineer</text>
<g clip-path="url(#type)">
  <text x="42" y="190"><tspan class="prompt">&gt;</tspan><tspan class="term" dx="10">agents, retrieval and evals in Python</tspan></text>
</g>
<rect x="44" y="176" width="9" height="18" fill="{t["ok"]}" class="cursor">
  <animate attributeName="x" begin="0.6s" dur="2.6s" values="44;424" fill="freeze"/></rect>
<text x="42" y="250" class="small">open source: transformers / celery / aiohttp / opentelemetry</text>

<text x="760" y="40" text-anchor="middle" class="small">one request, end to end</text>
{edge_svg}
<circle r="5" fill="url(#acc)">
  <animateMotion dur="{DUR}s" repeatCount="indefinite" path="{path}" keyPoints="0;1;1" keyTimes="{kp}" calcMode="linear"/>
</circle>
<circle r="10" fill="{t["a1"]}" opacity="{t["glow"]}" filter="url(#blur)">
  <animateMotion dur="{DUR}s" repeatCount="indefinite" path="{path}" keyPoints="0;1;1" keyTimes="{kp}" calcMode="linear"/>
</circle>
{"".join(glows)}
{"".join(nodes)}
</svg>'''


STATS = [
    ("13", "merged pull requests", "across 7 projects in 2026"),
    ("7.3 s → 0.5 ms", "Transformers tokenizer fix", "5,000-token worst case"),
    ("ROCLING 2026", "sole-author paper", "in the ACL Anthology"),
    ("5 talks", "CNCF, GDG and IEEE", "events in 2026"),
]


def stats(t):
    cards = []
    w, gap = 235, 20
    for i, (big, l1, l2) in enumerate(STATS):
        x = i * (w + gap)
        size = 30 if len(big) <= 8 else 24
        cards.append(f'''<g>
  <rect x="{x + 0.5}" y="0.5" width="{w - 1}" height="111" rx="12" fill="{t["panel"]}" stroke="{t["line"]}"/>
  <rect x="{x + 18}" y="20" width="0" height="3" rx="1.5" fill="url(#acc)"><animate attributeName="width" begin="{0.2 + 0.18 * i:.2f}s" dur="0.7s" values="0;28" fill="freeze"/></rect>
  <text x="{x + 18}" y="{52 if size == 30 else 50}" style="font:700 {size}px {SANS};fill:{t["text"]}">{big}</text>
  <text x="{x + 18}" y="79" style="font:600 16px {SANS};fill:{t["text"]}">{l1}</text>
  <text x="{x + 18}" y="99" style="font:400 14.5px {SANS};fill:{t["muted"]}">{l2}</text>
</g>''')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 112" width="1000" height="112" role="img" aria-label="13 merged pull requests across 7 projects. Transformers tokenizer fix from 7.3 seconds to 0.5 milliseconds. Sole-author ROCLING 2026 paper. 5 talks at CNCF, GDG and IEEE events.">
<defs><linearGradient id="acc" x1="0" x2="1"><stop offset="0" stop-color="{t["a1"]}"/><stop offset="1" stop-color="{t["a2"]}"/></linearGradient></defs>
{"".join(cards)}
</svg>'''


for name, t in THEMES.items():
    open(f"{OUT}/header-{name}.svg", "w").write(header(t))
    open(f"{OUT}/stats-{name}.svg", "w").write(stats(t))
print("ok")
