#!/usr/bin/env python3
"""Generate a warm, editorial 'Tech Arsenal' SVG panel with staggered chip animations.
Self-hosted (committed to the repo) so it always loads on GitHub."""

INK = "#17140f"; CORAL = "#ff5a3c"; HI = "#ffd23f"; PAPER = "#f3eee2"; MUTED = "#6b655a"

# grounded in the account's real repos (Flutter, Python/ML/CV, React/TS, Streamlit, AWS, etc.)
CATEGORIES = [
    ("LANGUAGES",            ["Python", "TypeScript", "JavaScript", "SQL", "Java", "C++", "C", "Dart", "HTML5 / CSS3"]),
    ("FRONTEND",             ["React 18 / 19", "Next.js", "TanStack Start", "Vite", "Tailwind CSS", "shadcn/ui", "Three.js", "WebGL", "Framer Motion", "Recharts"]),
    ("BACKEND & APIs",       ["FastAPI", "Flask", "Node.js", "SQLAlchemy 2.0", "Celery", "Pydantic", "REST APIs", "WebRTC", "Google OAuth2"]),
    ("AI · ML · CV",         ["YOLOv8", "OpenCV", "PyTorch", "Scikit-Learn", "Pandas", "NumPy", "Ollama (local LLMs)", "Groq (Llama-3)", "Roboflow"]),
    ("DATA · CLOUD · DEVOPS",["PostgreSQL", "Supabase", "Redis", "Firebase", "MongoDB", "SQLite", "Drizzle", "AWS", "GCP", "Docker", "Vercel", "Prometheus"]),
    ("TOOLS & PRACTICE",     ["Git & GitHub", "Pytest", "Vitest", "FlutterFlow", "Google Maps API", "PyMuPDF", "Skyfield (NASA JPL)", "ReportLab"]),
]

W = 1000
PAD_L = 52
CHAR_W = 7.3     # approx advance for 13px 600-weight
CHIP_PAD = 15
CHIP_H = 30
CHIP_GAP = 9
ROW_GAP = 12
CAT_GAP = 20
LABEL_H = 20

def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def chip_w(text):
    return int(len(text) * CHAR_W + CHIP_PAD * 2)

# layout pass
parts = []
css_delays = []
y = 118
idx = 0
right_limit = W - PAD_L
for label, skills in CATEGORIES:
    parts.append(('label', PAD_L, y, label))
    y += LABEL_H + 6
    x = PAD_L
    row_start = True
    for s in skills:
        w = chip_w(s)
        if not row_start and x + w > right_limit:
            x = PAD_L
            y += CHIP_H + ROW_GAP
        parts.append(('chip', x, y, s, w, idx))
        css_delays.append(idx)
        idx += 1
        x += w + CHIP_GAP
        row_start = False
    y += CHIP_H + CAT_GAP

H = y + 18
card_h = H - 32

# build svg
svg = []
svg.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Tech Arsenal">')
svg.append('  <defs><style>')
svg.append('    @keyframes rise { from{opacity:0; transform:translateY(10px)} to{opacity:1; transform:translateY(0)} }')
svg.append('    @keyframes draw { from{transform:scaleX(0)} to{transform:scaleX(1)} }')
svg.append('    .mark{transform-origin:52px 92px; animation:draw .6s cubic-bezier(.6,0,.2,1) .2s both}')
svg.append('    .chip{opacity:1; animation:rise .5s ease-out both}')
for i in css_delays:
    svg.append(f'    .c{i}{{animation-delay:{0.3 + i*0.045:.2f}s}}')
svg.append('    @media (prefers-reduced-motion: reduce){ .chip,.mark{animation:none!important; opacity:1!important; transform:none!important} }')
svg.append('  </style></defs>')

# card
svg.append(f'  <rect x="16" y="16" width="{W-32}" height="{card_h}" rx="22" fill="{PAPER}"/>')
svg.append(f'  <rect x="16" y="16" width="{W-32}" height="{card_h}" rx="22" fill="none" stroke="{INK}" stroke-width="2.5"/>')
# corner ticks
bx, by, bw = 16, 16, W-32
svg.append(f'  <g stroke="{INK}" stroke-width="2" stroke-linecap="round">')
svg.append(f'    <path d="M40 34 h16 M40 34 v16"/><path d="M{bx+bw-16} 34 h-16 M{bx+bw-16} 34 v16"/>')
svg.append(f'    <path d="M40 {by+card_h-18} h16 M40 {by+card_h-18} v-16"/><path d="M{bx+bw-16} {by+card_h-18} h-16 M{bx+bw-16} {by+card_h-18} v-16"/>')
svg.append('  </g>')
# title
svg.append(f'  <g transform="rotate(-1.4 52 88)"><rect class="mark" x="48" y="70" width="232" height="30" rx="5" fill="{HI}" fill-opacity="0.9"/></g>')
svg.append(f'  <text x="52" y="92" font-family="\'Segoe UI\',\'Helvetica Neue\',Arial,sans-serif" font-size="27" font-weight="800" letter-spacing="0.5" fill="{INK}">TECH ARSENAL</text>')
svg.append(f'  <text x="{W-52}" y="92" text-anchor="end" font-family="\'SFMono-Regular\',Consolas,monospace" font-size="13" fill="{MUTED}">// what I build with</text>')

# elements
for p in parts:
    if p[0] == 'label':
        _, x, yy, text = p
        svg.append(f'  <text x="{x}" y="{yy+14}" font-family="\'SFMono-Regular\',Consolas,monospace" font-size="13" font-weight="700" letter-spacing="1" fill="{CORAL}">{esc(text)}</text>')
    else:
        _, x, yy, text, w, i = p
        tx = x + w/2
        svg.append(f'  <g class="chip c{i}">')
        svg.append(f'    <rect x="{x}" y="{yy}" width="{w}" height="{CHIP_H}" rx="{CHIP_H//2}" fill="none" stroke="{INK}" stroke-width="1.8"/>')
        svg.append(f'    <text x="{tx:.0f}" y="{yy+20}" text-anchor="middle" font-family="\'Segoe UI\',\'Helvetica Neue\',Arial,sans-serif" font-size="13" font-weight="600" fill="{INK}">{esc(text)}</text>')
        svg.append('  </g>')

svg.append('</svg>')

with open('assets/skills.svg', 'w') as f:
    f.write("\n".join(svg) + "\n")
print(f"skills.svg written — {idx} chips, {W}x{H}")
