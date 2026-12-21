"""Generates the animated SVGs for the profile README.

Run: python assets/build.py   (writes assets/*.svg)
Every animation is CSS inside the SVG, so it plays when GitHub shows the file as an image,
and stops for viewers who ask for reduced motion.
"""
from pathlib import Path
from html import escape
import re

OUT = Path(__file__).parent
BG = "#0d1117"
FONT = "font-family:'JetBrains Mono','Fira Code',Consolas,monospace"
CALM = "@media (prefers-reduced-motion: reduce){*{animation:none!important;opacity:1!important}}"


def svg(w, h, body, css, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{escape(label)}"><title>{escape(label)}</title>'
            f'<style>text{{{FONT}}}{css}{CALM}</style>{body}</svg>')


LIGHT = {"#0d1117": "#ffffff", "#161b22": "#f6f8fa", "#30363d": "#d0d7de", "#e6edf3": "#1f2328",
         "#ffffff": "#1f2328", "#8b949e": "#59636e", "#7df9ff": "#0a7ea4", "#3fb950": "#1a7f37",
         "#d2a8ff": "#8250df", "#ffa657": "#bc4c00", "#ff7b72": "#cf222e", "#79c0ff": "#0969da",
         "#f2cc60": "#9a6700"}


def write(name, text):
    """Writes the dark SVG and a light twin (same file name with -light)."""
    (OUT / name).write_text(text, encoding="utf-8")
    light = re.sub("|".join(LIGHT), lambda m: LIGHT[m[0]], text)
    (OUT / name.replace(".svg", "-light.svg")).write_text(light, encoding="utf-8")


# 1. Header: a server boot log, then the name
def header():
    lines = [
        ("[  OK  ]", "Started docker.service", "#3fb950"),
        ("[  OK  ]", "Reloaded caddy: config valid", "#3fb950"),
        ("[  OK  ]", "pm2: production apps online", "#3fb950"),
        ("[  OK  ]", "Muster: preconditions checked", "#3fb950"),
        ("[ INFO ]", "Reached target: syed-mawahid", "#7df9ff"),
    ]
    body = [f'<rect width="900" height="300" rx="14" fill="{BG}"/>',
            '<rect width="900" height="300" rx="14" fill="url(#g)" opacity=".35"/>',
            '<defs><radialGradient id="g" cx="85%" cy="10%" r="80%"><stop offset="0" stop-color="#7df9ff"/>'
            '<stop offset="1" stop-color="#0d1117" stop-opacity="0"/></radialGradient></defs>']
    css = ".l{opacity:0;animation:in .3s ease forwards}.n{opacity:0;animation:in .6s ease forwards 2.4s}" \
          ".s{opacity:0;animation:in .6s ease forwards 2.9s}.c{animation:blink 1.1s cubic-bezier(.65,0,.35,1) infinite;filter:drop-shadow(0 0 4px #7df9ff)}" \
          "@keyframes in{to{opacity:1}}@keyframes blink{0%,40%{opacity:1}55%,85%{opacity:.08}100%{opacity:1}}"
    for i, (tag, msg, col) in enumerate(lines):
        y = 40 + i * 24
        body.append(f'<g class="l" style="animation-delay:{i*0.4:.1f}s"><text x="32" y="{y}" fill="{col}" font-size="14">{tag}</text>'
                    f'<text x="120" y="{y}" fill="#8b949e" font-size="14">{escape(msg)}</text></g>')
    body.append('<text class="n" x="32" y="218" fill="#ffffff" font-size="46" font-weight="700">Syed Mawahid</text>')
    body.append('<text class="s" x="34" y="256" fill="#7df9ff" font-size="18">DevOps Engineer · AI in production</text>')
    body.append('<rect class="c" x="410" y="243" width="9" height="18" rx="1.5" fill="#7df9ff"/>')
    write("header.svg", svg(900, 300, "".join(body), css, "Syed Mawahid, DevOps Engineer, AI in production"))


# 2. Stack: a status board that lights up
def stack():
    groups = [
        ("ops", "#3fb950", ["Linux", "Docker", "Caddy", "Nginx", "pm2", "GitHub Actions", "AWS"]),
        ("code", "#7df9ff", ["TypeScript", "Python", "Node.js", "FastAPI", "Next.js", "React"]),
        ("data + ai", "#d2a8ff", ["PostgreSQL", "DuckDB", "Gemini", "Claude", "MCP"]),
    ]
    body = [f'<rect width="900" height="210" rx="14" fill="{BG}" stroke="#30363d"/>']
    css = ".p{opacity:.25;animation:on .4s ease forwards}.d{animation:pulse 2.4s ease-in-out infinite}" \
          "@keyframes on{to{opacity:1}}@keyframes pulse{50%{opacity:.3}}"
    k = 0
    for gi, (name, col, items) in enumerate(groups):
        y = 34 + gi * 60
        body.append(f'<text x="28" y="{y+22}" fill="#8b949e" font-size="13">{name}</text>')
        x = 130
        for it in items:
            w = 22 + len(it) * 8.4
            body.append(f'<g class="p" style="animation-delay:{0.12*k:.2f}s">'
                        f'<rect x="{x}" y="{y}" width="{w:.0f}" height="34" rx="8" fill="#161b22" stroke="{col}" stroke-opacity=".6"/>'
                        f'<circle class="d" cx="{x+12}" cy="{y+17}" r="3.5" fill="{col}" style="animation-delay:{0.2*k:.1f}s"/>'
                        f'<text x="{x+22}" y="{y+22}" fill="#e6edf3" font-size="13">{escape(it)}</text></g>')
            x += w + 10
            k += 1
    write("stack.svg", svg(900, 210, "".join(body), css, "Tech stack status board"))


# 3. Now building: a pipeline with a pulse moving along it
def pipeline():
    steps = [("Muster", "pre-deploy checks"), ("blast-guard", "agent command guard"),
             ("reboot-doctor", "survives a reboot?"), ("Roman Urdu bench", "LLM eval dataset")]
    body = [f'<rect width="900" height="170" rx="14" fill="{BG}" stroke="#30363d"/>',
            '<line x1="110" y1="70" x2="790" y2="70" stroke="#30363d" stroke-width="3"/>',
            '<circle class="m" cx="110" cy="70" r="6" fill="#ffa657"/>']
    css = ".m{animation:move 4s ease-in-out infinite}@keyframes move{0%{transform:translateX(0)}100%{transform:translateX(680px)}}" \
          ".s{opacity:0;animation:in .5s ease forwards}@keyframes in{to{opacity:1}}"
    for i, (t, sub) in enumerate(steps):
        x = 110 + i * 226.7
        body.append(f'<g class="s" style="animation-delay:{0.3*i:.1f}s"><circle cx="{x:.0f}" cy="70" r="13" fill="#161b22" stroke="#ffa657" stroke-width="2"/>'
                    f'<text x="{x:.0f}" y="75" fill="#ffa657" font-size="13" text-anchor="middle">{i+1}</text>'
                    f'<text x="{x:.0f}" y="112" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">{escape(t)}</text>'
                    f'<text x="{x:.0f}" y="134" fill="#8b949e" font-size="12" text-anchor="middle">{escape(sub)}</text></g>')
    body.append('<text x="28" y="34" fill="#8b949e" font-size="13">$ now_building --pipeline</text>')
    write("pipeline.svg", svg(900, 170, "".join(body), css, "Now building: Muster, blast-guard, reboot-doctor, Roman Urdu benchmark"))


# 4. Project cards: one theme each
CARDS = [
    ("muster", "Muster", "Checks your real server before traffic moves", "#7df9ff", "product"),
    ("blast-guard", "blast-guard", "Stops coding agents running pm2 kill-class commands", "#ff7b72", "open source"),
    ("p2p", "P2P Swarm vs Client-Server", "BitTorrent-style swarm on a Mininet routed topology", "#3fb950", "computer networks"),
    ("adaptiq", "AdaptIQ", "Adaptive analytics UI for an HCI study", "#d2a8ff", "hci"),
    ("align", "Align-AI", "Semantic resume matcher with hybrid scoring", "#79c0ff", "ai"),
    ("investigator", "AI DevOps Investigator", "Agent that investigates production incidents via MCP", "#ffa657", "agents"),
    ("swiftdrop", "SwiftDrop", "Last-mile logistics on PostgreSQL row-level locking", "#f2cc60", "databases"),
]


def cards():
    css = ".scan{animation:scan 3.2s linear infinite}@keyframes scan{0%{transform:translateY(-10px)}100%{transform:translateY(130px)}}" \
          ".dot{animation:pulse 1.8s ease-in-out infinite}@keyframes pulse{50%{opacity:.25}}"
    for key, title, sub, col, tag in CARDS:
        body = (f'<defs><linearGradient id="s" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="{col}" stop-opacity="0"/>'
                f'<stop offset="1" stop-color="{col}" stop-opacity=".25"/></linearGradient>'
                f'<clipPath id="c"><rect width="440" height="120" rx="12"/></clipPath></defs>'
                f'<g clip-path="url(#c)"><rect width="440" height="120" fill="{BG}"/>'
                f'<rect class="scan" width="440" height="14" fill="url(#s)"/></g>'
                f'<rect x=".5" y=".5" width="439" height="119" rx="12" fill="none" stroke="{col}" stroke-opacity=".55"/>'
                f'<circle class="dot" cx="24" cy="26" r="5" fill="{col}"/>'
                f'<text x="38" y="31" fill="{col}" font-size="12">{escape(tag)}</text>'
                f'<text x="20" y="68" fill="#ffffff" font-size="20" font-weight="700">{escape(title)}</text>'
                f'<text x="20" y="96" fill="#8b949e" font-size="12.5">{escape(sub)}</text>')
        write(f"card-{key}.svg", svg(440, 120, body, css, f"{title}: {sub}"))


# 5. Section titles: a command being typed
def titles():
    for key, cmd, col in [("whoami", "whoami", "#7df9ff"), ("stack", "systemctl status stack", "#3fb950"),
                          ("building", "now_building", "#ffa657"), ("projects", "ls ./projects", "#d2a8ff"),
                          ("activity", "git log --graph", "#79c0ff"), ("til", "cat ~/til", "#3fb950"), ("writing", "curl ~/writing/rss.xml", "#ffa657"), ("contact", "ssh syed@connect", "#7df9ff")]:
        n = len(cmd)
        w = 60 + n * 11
        css = (".t{animation:fade .6s ease both}@keyframes fade{from{opacity:0}}"
               f".c{{animation:b 1.1s cubic-bezier(.65,0,.35,1) infinite;filter:drop-shadow(0 0 3px {col})}}"
               "@keyframes b{0%,40%{opacity:1}55%,85%{opacity:.08}100%{opacity:1}}")
        body = (f'<text x="0" y="26" fill="{col}" font-size="20" font-weight="700">&gt;</text>'
                f'<text class="t" x="22" y="26" fill="#e6edf3" font-size="20">{escape(cmd)}</text>'
                f'<rect class="c" x="{30+n*12.05:.0f}" y="11" width="9" height="19" rx="1.5" fill="{col}"/>')
        write(f"title-{key}.svg", svg(w + 40, 40, body, css, cmd))


# 6. Footer: the connection closes
def footer():
    css = ".a{opacity:0;animation:in .4s forwards}@keyframes in{to{opacity:1}}"
    rows = [("$ exit", "#e6edf3"), ("logout", "#8b949e"), ("Connection to syed-mawahid closed. Thanks for reading.", "#7df9ff")]
    body = [f'<rect width="900" height="120" rx="14" fill="{BG}" stroke="#30363d"/>']
    for i, (t, c) in enumerate(rows):
        body.append(f'<text class="a" style="animation-delay:{0.6*i:.1f}s" x="28" y="{40+i*26}" fill="{c}" font-size="14">{escape(t)}</text>')
    write("footer.svg", svg(900, 120, "".join(body), css, "exit, connection closed"))


if __name__ == "__main__":
    header(); stack(); pipeline(); cards(); titles(); footer()
    print("wrote", len(list(OUT.glob("*.svg"))), "svgs")
