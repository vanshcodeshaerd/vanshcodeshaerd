#!/usr/bin/env python3
"""THE GRIND, a self-hosted contribution panel on a cream card (visible on any theme).
Uses REAL data from data/contrib.json when present (written by scripts/fetch_contrib.py in CI);
otherwise falls back to a representative pattern so local previews still render."""
import json, os, random, datetime
random.seed(7)

INK="#17140f"; CORAL="#ff5a3c"; HI="#ffd23f"; PAPER="#f3eee2"; MUTED="#6b655a"
RAMP=["#e7e0cf","#ffd59e","#ffb06b","#ff8347","#ff5a3c"]  # L0..L4
CELL, GAP = 13, 3
STEP = CELL+GAP
GX, GY = 70, 104
MONTHS=["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
DAYLBL={1:"Mon",3:"Wed",5:"Fri"}

weeks=None; total=None
if os.path.exists("data/contrib.json"):
    try:
        d=json.load(open("data/contrib.json"))
        weeks=d.get("weeks"); total=d.get("total")
    except Exception:
        weeks=None

if weeks:
    COLS=len(weeks)
    grid=[[0]*7 for _ in range(COLS)]
    month_at={}; prev_m=None
    for c,w in enumerate(weeks):
        if w:
            m=int(w[0]["date"][5:7])
            if m!=prev_m: month_at[c]=MONTHS[m-1]; prev_m=m
        for dd in w:
            wd=(datetime.date.fromisoformat(dd["date"]).weekday()+1)%7  # make Sun=0
            grid[c][wd]=dd["level"]
    def lvl(c,r): return grid[c][r]
else:
    COLS=52; cache={}
    def lvl(c,r):
        if (c,r) in cache: return cache[(c,r)]
        base=random.random(); recent=c/COLS
        v=base*0.6+recent*0.5
        if random.random()<0.24: v+=0.4
        out=0 if v<0.16 else 1 if v<0.38 else 2 if v<0.60 else 3 if v<0.80 else 4
        cache[(c,r)]=out; return out
    month_at={int(i*(COLS/12)):MONTHS[i] for i in range(12)}

W = GX + COLS*STEP + 30
H = 272
RIDE_PX=(COLS-1)*STEP
RY = GY+3*STEP+CELL//2
sub = f"// {total:,} contributions this year" if total else "// contribution log"

s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Contribution grid">']
s.append('  <defs><style>')
s.append('    @keyframes pop{from{opacity:0;transform:scale(.4)}to{opacity:1;transform:scale(1)}}')
s.append('    @keyframes draw{from{transform:scaleX(0)}to{transform:scaleX(1)}}')
s.append('    @keyframes ride{0%{transform:translate('+str(GX+6)+'px,'+str(RY)+'px)}100%{transform:translate('+str(GX+6+RIDE_PX)+'px,'+str(RY)+'px)}}')
s.append('    @keyframes chomp{0%,100%{transform:rotate(0)}50%{transform:rotate(32deg)}}')
s.append('    @keyframes chompB{0%,100%{transform:rotate(0)}50%{transform:rotate(-32deg)}}')
s.append('    .cell{transform-box:fill-box;transform-origin:center;opacity:1;animation:pop .35s ease-out both}')
s.append('    .mark{transform-origin:70px 60px;animation:draw .6s cubic-bezier(.6,0,.2,1) .2s both}')
s.append('    .pac{animation:ride 7s linear infinite}')
s.append('    .jaw{transform-box:fill-box;transform-origin:0% 50%;animation:chomp .45s ease-in-out infinite}')
s.append('    .jawB{transform-box:fill-box;transform-origin:0% 50%;animation:chompB .45s ease-in-out infinite}')
s.append('    @media (prefers-reduced-motion:reduce){.cell,.mark,.jaw,.jawB{animation:none!important;opacity:1!important;transform:none!important}.pac{animation:none!important}}')
s.append('  </style></defs>')
s.append(f'  <rect x="16" y="16" width="{W-32}" height="{H-32}" rx="22" fill="{PAPER}"/>')
s.append(f'  <rect x="16" y="16" width="{W-32}" height="{H-32}" rx="22" fill="none" stroke="{INK}" stroke-width="2.5"/>')
s.append(f'  <g stroke="{INK}" stroke-width="2" stroke-linecap="round">'
         f'<path d="M40 34 h16 M40 34 v16"/><path d="M{W-40} 34 h-16 M{W-40} 34 v16"/>'
         f'<path d="M40 {H-18} h16 M40 {H-18} v-16"/><path d="M{W-40} {H-18} h-16 M{W-40} {H-18} v-16"/></g>')
s.append(f'  <g transform="rotate(-1.4 70 60)"><rect class="mark" x="66" y="40" width="168" height="30" rx="5" fill="{HI}" fill-opacity="0.9"/></g>')
s.append(f'  <text x="72" y="62" font-family="\'Segoe UI\',\'Helvetica Neue\',Arial,sans-serif" font-size="25" font-weight="800" letter-spacing="0.5" fill="{INK}">THE GRIND</text>')
s.append(f'  <text x="{W-40}" y="62" text-anchor="end" font-family="\'SFMono-Regular\',Consolas,monospace" font-size="12" fill="{MUTED}">{sub}</text>')
for c,m in month_at.items():
    mx=GX+c*STEP
    s.append(f'  <text x="{mx}" y="{GY-6}" font-family="\'SFMono-Regular\',Consolas,monospace" font-size="10" fill="{MUTED}">{m}</text>')
for r,lbl in DAYLBL.items():
    s.append(f'  <text x="{GX-10}" y="{GY+r*STEP+CELL-2}" text-anchor="end" font-family="\'SFMono-Regular\',Consolas,monospace" font-size="9" fill="{MUTED}">{lbl}</text>')
n=0
for c in range(COLS):
    for r in range(7):
        x=GX+c*STEP; y=GY+r*STEP
        s.append(f'  <rect class="cell" style="animation-delay:{0.25+(c*0.009):.2f}s" x="{x}" y="{y}" width="{CELL}" height="{CELL}" rx="3" fill="{RAMP[lvl(c,r)]}"/>')
        n+=1
lx=W-250; ly=H-30
s.append(f'  <text x="{lx}" y="{ly+11}" font-family="\'SFMono-Regular\',Consolas,monospace" font-size="11" fill="{MUTED}">Less</text>')
for k in range(5):
    s.append(f'  <rect x="{lx+36+k*18}" y="{ly}" width="13" height="13" rx="3" fill="{RAMP[k]}"/>')
s.append(f'  <text x="{lx+36+5*18+6}" y="{ly+11}" font-family="\'SFMono-Regular\',Consolas,monospace" font-size="11" fill="{MUTED}">More</text>')
s.append(f'  <g class="pac" transform="translate({GX+6},{RY})">')
s.append(f'    <circle r="10" fill="{HI}" stroke="{INK}" stroke-width="1.6"/>')
s.append(f'    <circle cx="2" cy="-4" r="1.4" fill="{INK}"/>')
s.append(f'    <path class="jaw"  d="M0 0 L11 -1 L11 -8 A10 10 0 0 0 1 -9 Z" fill="{PAPER}"/>')
s.append(f'    <path class="jawB" d="M0 0 L11 1 L11 8 A10 10 0 0 1 1 9 Z" fill="{PAPER}"/>')
s.append('  </g>')
s.append('</svg>')
open("assets/contrib.svg","w").write("\n".join(s)+"\n")
print(f"contrib.svg {W}x{H}, {n} cells, {'REAL total='+str(total) if weeks else 'fallback pattern'}")
