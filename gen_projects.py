#!/usr/bin/env python3
"""Generate warm editorial 'project card' SVGs (self-hosted, always-load, on-brand)."""

INK="#17140f"; CORAL="#ff5a3c"; HI="#ffd23f"; PAPER="#f3eee2"; MUTED="#6b655a"; SUB="#4a463f"
W, H = 520, 312

PROJECTS = [
  dict(id="skymap", tag="3D · AR", title="SkyMap AR",
       desc="Real-time 3D & AR astronomical observatory. Star positions from NASA JPL DE421 ephemerides; browser-native AR fusing WebRTC camera + device-orientation sensors.",
       stack=["React 18","Three.js","WebGL","FastAPI","Skyfield","OpenCV"], link="→ Code"),
  dict(id="sunsight", tag="AI · CV", title="SunSight Intel",
       desc="Full-stack geospatial SaaS that auto-detects rooftop solar panels from satellite imagery via a custom YOLOv8 pipeline. Async, Dockerized, Prometheus-observed.",
       stack=["YOLOv8","FastAPI","React","PostgreSQL","Celery","Docker"], link="→ Portfolio"),
  dict(id="sparse", tag="LLM · NLP", title="SPARSE",
       desc="Protocol-agnostic pipeline turning multi-page clinical-trial PDFs into plain-language investigator reports — on a local LLM, zero cloud calls, citation-verified.",
       stack=["Python","FastAPI","Ollama","PyMuPDF"], link="→ Portfolio"),
  dict(id="healthai", tag="AI · Web", title="HealthAI",
       desc="Multi-stakeholder healthcare platform: patient / doctor / hospital / pharmacy portals, AI symptom triage, SOAP notes, and a trilingual browser voice agent.",
       stack=["React 19","TanStack","PostgreSQL","AI Gateway","Recharts"], link="→ Portfolio"),
  dict(id="campusqc", tag="Full-Stack", title="Campus Quick-Commerce",
       desc="Mobile-first multi-role campus ordering — Customer, Runner, Vendor & Admin surfaces, real-time tracking, COD & SOS. Postgres RLS + versioned migrations.",
       stack=["React 19","TanStack","Supabase","Drizzle","Vitest"], link="→ Portfolio"),
  dict(id="handcv", tag="Computer Vision", title="Hand Gesture CV",
       desc="Real-time hand-gesture recognition with computer vision — live camera inference mapping detected gestures to on-screen controls.",
       stack=["Python","OpenCV","NumPy"], link="→ Code"),
]

def esc(t): return t.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")

def wrap(text, max_chars):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur)+len(w)+1 <= max_chars: cur = (cur+" "+w).strip()
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def chip_w(t): return int(len(t)*6.3 + 22)

def card(p):
    cx, cy, cw, ch = 12, 12, W-24, H-24
    s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{esc(p["title"])}">']
    s.append('  <defs><style>')
    s.append('    @keyframes rise{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:translateY(0)}}')
    s.append('    @keyframes draw{from{transform:scaleX(0)}to{transform:scaleX(1)}}')
    s.append('    @keyframes nudge{0%,100%{transform:translateX(0)}50%{transform:translateX(4px)}}')
    s.append('    .u{transform-origin:40px 86px;animation:draw .6s cubic-bezier(.6,0,.2,1) .25s both}')
    s.append('    .c{opacity:1;animation:rise .5s ease-out both}')
    s.append('    .arw{animation:nudge 1.4s ease-in-out infinite}')
    for i in range(12): s.append(f'    .d{i}{{animation-delay:{.35+i*.05:.2f}s}}')
    s.append('    @media (prefers-reduced-motion:reduce){.u,.c,.arw{animation:none!important;opacity:1!important;transform:none!important}}')
    s.append('  </style></defs>')
    # card + ticks
    s.append(f'  <rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="20" fill="{PAPER}"/>')
    s.append(f'  <rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="20" fill="none" stroke="{INK}" stroke-width="2.5"/>')
    s.append(f'  <g stroke="{INK}" stroke-width="2" stroke-linecap="round">')
    s.append(f'    <path d="M34 30 h14 M34 30 v14"/><path d="M{cx+cw-12} 30 h-14 M{cx+cw-12} 30 v14"/>')
    s.append(f'    <path d="M34 {cy+ch-6} h14 M34 {cy+ch-6} v-14"/><path d="M{cx+cw-12} {cy+ch-6} h-14 M{cx+cw-12} {cy+ch-6} v-14"/>')
    s.append('  </g>')
    # category tag (top-right)
    s.append(f'  <text x="{W-40}" y="56" text-anchor="end" font-family="\'SFMono-Regular\',Consolas,monospace" font-size="12" font-weight="700" letter-spacing="1" fill="{CORAL}">{esc(p["tag"].upper())}</text>')
    # marker + title
    s.append(f'  <rect x="40" y="46" width="12" height="12" rx="3" fill="{CORAL}"/>')
    s.append(f'  <text x="62" y="62" font-family="\'Segoe UI\',\'Helvetica Neue\',Arial,sans-serif" font-size="23" font-weight="800" letter-spacing="-0.5" fill="{INK}">{esc(p["title"])}</text>')
    s.append(f'  <rect class="u" x="40" y="78" width="64" height="4" rx="2" fill="{CORAL}"/>')
    # description
    y=110
    for i,line in enumerate(wrap(p["desc"], 62)[:4]):
        s.append(f'  <text class="c d{i}" x="40" y="{y}" font-family="\'Segoe UI\',\'Helvetica Neue\',Arial,sans-serif" font-size="14" fill="{SUB}">{esc(line)}</text>')
        y+=22
    # stack chips (bottom, up to 2 rows)
    x=40; cyc=H-92; row=0
    right=W-36
    for i,t in enumerate(p["stack"]):
        w=chip_w(t)
        if x+w>right:
            x=40; cyc+=34; row+=1
            if row>1: break
        s.append(f'  <g class="c d{6+i}"><rect x="{x}" y="{cyc}" width="{w}" height="26" rx="13" fill="none" stroke="{INK}" stroke-width="1.6"/>'
                 f'<text x="{x+w//2}" y="{cyc+17}" text-anchor="middle" font-family="\'SFMono-Regular\',Consolas,monospace" font-size="11" fill="{INK}">{esc(t)}</text></g>')
        x+=w+8
    # link cue (bottom-left)
    label=p["link"]
    s.append(f'  <g class="arw"><text x="40" y="{H-26}" font-family="\'Segoe UI\',\'Helvetica Neue\',Arial,sans-serif" font-size="13.5" font-weight="700" fill="{CORAL}">{esc(label)}</text></g>')
    s.append('</svg>')
    return "\n".join(s)+"\n"

import os
os.makedirs("assets/projects", exist_ok=True)
for p in PROJECTS:
    open(f"assets/projects/{p['id']}.svg","w").write(card(p))
print("wrote", len(PROJECTS), "project cards")
