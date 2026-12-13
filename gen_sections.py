#!/usr/bin/env python3
"""Generate experience.svg (stacked rows) and services.svg (3 panels) in the warm card style."""

INK="#17140f"; CORAL="#ff5a3c"; HI="#ffd23f"; PAPER="#f3eee2"; MUTED="#6b655a"; SUB="#4a463f"

def esc(t): return t.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")

def wrap(text, n):
    words,lines,cur=text.split(),[],""
    for w in words:
        if len(cur)+len(w)+1<=n: cur=(cur+" "+w).strip()
        else: lines.append(cur); cur=w
    if cur: lines.append(cur)
    return lines

def ticks(x,y,w,h):
    return (f'  <g stroke="{INK}" stroke-width="2" stroke-linecap="round">'
            f'<path d="M{x+18} {y+14} h12 M{x+18} {y+14} v12"/><path d="M{x+w-18} {y+14} h-12 M{x+w-18} {y+14} v12"/>'
            f'<path d="M{x+18} {y+h-14} h12 M{x+18} {y+h-14} v-12"/><path d="M{x+w-18} {y+h-14} h-12 M{x+w-18} {y+h-14} v-12"/></g>')

# ---------------- EXPERIENCE ----------------
EXP=[
 dict(tag="LEADERSHIP · CLOUD", when="SEP 2026 — NOW",
      title="AWS Campus Leader  —  Amazon Web Services",
      desc="Cloud-computing workshops, hands-on labs & AWS certification drives for Navrachana University."),
 dict(tag="COMMUNITY · SPEAKING", when="SEP 2025 — NOW",
      title="Community Lead & Technical Speaker  —  NeoFolks",
      desc="RAG workshop series, the 'Pull to Commit' program & flagship Hacktoberfest — org, budgets & recruiting."),
 dict(tag="ML / CV · INTERNSHIP", when="JAN — APR 2026",
      title="Software Developer Intern  —  Sarvada Software Solutions",
      desc="Built ML / computer-vision systems in Python; shipped FastAPI inference APIs from prototype to production."),
]
W=1000; ch=108; gap=14
H=16+len(EXP)*ch+(len(EXP)-1)*gap+16
s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Experience and leadership">']
s.append('  <defs><style>')
s.append('    @keyframes rise{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:translateY(0)}}')
s.append('    .c{opacity:1;animation:rise .55s ease-out both}')
for i in range(len(EXP)): s.append(f'    .r{i}{{animation-delay:{.15+i*.15:.2f}s}}')
s.append('    @media (prefers-reduced-motion:reduce){.c{animation:none!important;opacity:1!important;transform:none!important}}')
s.append('  </style></defs>')
y=16
for i,e in enumerate(EXP):
    x=16; w=W-32
    s.append(f'  <g class="c r{i}">')
    s.append(f'    <rect x="{x}" y="{y}" width="{w}" height="{ch}" rx="18" fill="{PAPER}"/>')
    s.append(f'    <rect x="{x}" y="{y}" width="{w}" height="{ch}" rx="18" fill="none" stroke="{INK}" stroke-width="2.3"/>')
    s.append(f'    <rect x="{x+14}" y="{y+18}" width="5" height="{ch-36}" rx="2.5" fill="{CORAL}"/>')
    s.append(f'    <text x="{x+40}" y="{y+34}" font-family="\'SFMono-Regular\',Consolas,monospace" font-size="12" font-weight="700" letter-spacing="1.5" fill="{CORAL}">{esc(e["tag"])}</text>')
    s.append(f'    <text x="{x+w-28}" y="{y+34}" text-anchor="end" font-family="\'SFMono-Regular\',Consolas,monospace" font-size="12" font-weight="700" letter-spacing="1" fill="{MUTED}">{esc(e["when"])}</text>')
    s.append(f'    <text x="{x+40}" y="{y+66}" font-family="\'Segoe UI\',\'Helvetica Neue\',Arial,sans-serif" font-size="21" font-weight="800" letter-spacing="-0.3" fill="{INK}">{esc(e["title"])}</text>')
    s.append(f'    <text x="{x+40}" y="{y+92}" font-family="\'Segoe UI\',\'Helvetica Neue\',Arial,sans-serif" font-size="14" fill="{SUB}">{esc(e["desc"])}</text>')
    s.append('  </g>')
    y+=ch+gap
s.append('</svg>')
open("assets/experience.svg","w").write("\n".join(s)+"\n")

# ---------------- SERVICES ----------------
SVC=[
 dict(icon="ai", title="Applied AI & CV",
      desc="YOLOv8 detection pipelines, OpenCV, local LLMs (Ollama / Groq) and document-intelligence systems."),
 dict(icon="stack", title="Full-Stack Platforms",
      desc="React / TypeScript + FastAPI / Node — multi-role, real-time, production-ready web apps."),
 dict(icon="api", title="Backends & APIs",
      desc="FastAPI inference services, Postgres / Supabase, auth, Docker & observability baked in."),
]
W2=1000; mh=16; g=18; pw=(W2-2*16-2*g)//3; ph=200; H2=232
def icon(kind,cx,cy):
    if kind=="ai":   # robot head
        return (f'<g stroke="{INK}" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round">'
                f'<rect x="{cx-20}" y="{cy-14}" width="40" height="34" rx="9"/>'
                f'<line x1="{cx}" y1="{cy-14}" x2="{cx}" y2="{cy-24}"/><circle cx="{cx}" cy="{cy-26}" r="3" fill="{CORAL}" stroke="none"/>'
                f'<circle cx="{cx-9}" cy="{cy+1}" r="3.2" fill="{CORAL}" stroke="none"/><circle cx="{cx+9}" cy="{cy+1}" r="3.2" fill="{CORAL}" stroke="none"/>'
                f'<line x1="{cx-8}" y1="{cy+11}" x2="{cx+8}" y2="{cy+11}"/></g>')
    if kind=="stack":  # layers
        return (f'<g stroke="{INK}" stroke-width="2.4" fill="none" stroke-linejoin="round">'
                f'<path d="M{cx} {cy-16} l22 11 l-22 11 l-22 -11 Z" fill="{CORAL}" fill-opacity="0.18"/>'
                f'<path d="M{cx-22} {cy+2} l22 11 l22 -11"/><path d="M{cx-22} {cy+10} l22 11 l22 -11"/></g>')
    # api / server
    return (f'<g stroke="{INK}" stroke-width="2.4" fill="none" stroke-linecap="round">'
            f'<rect x="{cx-22}" y="{cy-16}" width="44" height="14" rx="4"/><rect x="{cx-22}" y="{cy+4}" width="44" height="14" rx="4"/>'
            f'<circle cx="{cx-13}" cy="{cy-9}" r="2.4" fill="{CORAL}" stroke="none"/><circle cx="{cx-13}" cy="{cy+11}" r="2.4" fill="{CORAL}" stroke="none"/></g>')
s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W2} {H2}" width="{W2}" height="{H2}" role="img" aria-label="What I can build for you">']
s.append('  <defs><style>')
s.append('    @keyframes rise{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:translateY(0)}}')
s.append('    .c{opacity:1;animation:rise .55s ease-out both}')
for i in range(3): s.append(f'    .p{i}{{animation-delay:{.15+i*.15:.2f}s}}')
s.append('    @media (prefers-reduced-motion:reduce){.c{animation:none!important;opacity:1!important;transform:none!important}}')
s.append('  </style></defs>')
for i,v in enumerate(SVC):
    x=16+i*(pw+g); y=16
    cx=x+pw//2
    s.append(f'  <g class="c p{i}">')
    s.append(f'    <rect x="{x}" y="{y}" width="{pw}" height="{ph}" rx="18" fill="{PAPER}"/>')
    s.append(f'    <rect x="{x}" y="{y}" width="{pw}" height="{ph}" rx="18" fill="none" stroke="{INK}" stroke-width="2.3"/>')
    s.append("    "+ticks(x,y,pw,ph).strip())
    s.append("    "+icon(v["icon"], cx, y+52))
    s.append(f'    <text x="{cx}" y="{y+96}" text-anchor="middle" font-family="\'Segoe UI\',\'Helvetica Neue\',Arial,sans-serif" font-size="18" font-weight="800" fill="{INK}">{esc(v["title"])}</text>')
    yy=y+124
    for line in wrap(v["desc"],34)[:4]:
        s.append(f'    <text x="{cx}" y="{yy}" text-anchor="middle" font-family="\'Segoe UI\',\'Helvetica Neue\',Arial,sans-serif" font-size="13.5" fill="{SUB}">{esc(line)}</text>')
        yy+=21
    s.append('  </g>')
s.append('</svg>')
open("assets/services.svg","w").write("\n".join(s)+"\n")
print("wrote experience.svg + services.svg")
