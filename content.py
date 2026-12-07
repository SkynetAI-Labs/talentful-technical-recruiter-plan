# Talentful case study: Senior Technical Recruiter (6-month FTC). Used by app.py (Streamlit) and build_preview.py.
INK, CORAL, LILAC, MINT, PALE = "#000000", "#C9A646", "#8C6D1F", "#E6C766", "#141414"
COLS = ["ink", "coral", "lilac", "mint"]
HEX = {"ink": INK, "coral": CORAL, "lilac": LILAC, "mint": MINT}

CSS = f"""
.cs {{ font-family:'Helvetica Neue', Arial, sans-serif; color:#1F1E2E; max-width:1150px; margin:0 auto; }}
.cs p, .cs li {{ line-height:1.6; color:#1F1E2E; }}
.cs .banner {{ background:{INK}; border-radius:14px 14px 0 0; padding:1.9rem 2.2rem 1.6rem; position:relative; overflow:hidden; }}
.cs .stripe {{ height:6px; background:linear-gradient(90deg,#8C6D1F,#E6C766,#8C6D1F); border-radius:0 0 14px 14px; margin-bottom:1.2rem; }}
.cs .tag {{ display:inline-block; background:#7C3AED; color:#FFFFFF; font-weight:800; font-size:0.95rem; letter-spacing:0.06em; text-transform:uppercase; padding:0.35rem 0.8rem; border-radius:6px; }}
.cs .btitle {{ color:#FFFFFF; font-size:2.1rem; font-weight:800; margin:0.8rem 0 0.4rem; line-height:1.2; max-width:680px; }}
.cs .btitle .co {{ color:#C4B5FD; }}
.cs .bsub {{ color:#D6CCF2; font-size:1.05rem; max-width:660px; }}
.cs .by {{ color:#FFFFFF; margin-top:1rem; font-size:0.95rem; }}
.cs .by a {{ color:#C4B5FD; text-decoration:none; font-weight:700; }}
.cs .orbs {{ position:absolute; right:30px; top:26px; width:280px; height:150px; }}
.cs .orb {{ position:absolute; border-radius:50%; }}
.cs .kpis {{ display:grid; grid-template-columns:repeat(4,1fr); gap:0.9rem; margin:0 0 1.2rem; }}
.cs .kpi {{ background:{PALE}; border-top:6px solid {CORAL}; border-radius:8px; padding:0.9rem 1rem; }}
.cs .kpi .v {{ font-size:1.7rem; font-weight:800; color:{INK}; }}
.cs .kpi .l {{ font-size:0.85rem; color:#5A5870; }}
.cs .nav {{ display:flex; flex-wrap:wrap; gap:0.45rem; margin:0 0 1.4rem; }}
.cs .nav a {{ text-decoration:none; font-weight:700; font-size:0.86rem; padding:0.5rem 0.85rem; border-radius:8px; color:#FFFFFF; }}
.cs .c-ink {{ background:{INK}; color:#FFFFFF; }} .cs .c-coral {{ background:{CORAL}; color:#FFFFFF; }}
.cs .c-lilac {{ background:{LILAC}; color:#FFFFFF; }} .cs .c-mint {{ background:{MINT}; color:#FFFFFF; }}
.cs .nav a.c-ink, .cs .nav a.c-coral, .cs .nav a.c-lilac, .cs .nav a.c-mint {{ color:#FFFFFF; }}
.cs .block {{ border:1px solid #E4DCFA; border-radius:12px; overflow:hidden; margin:0 0 1.6rem; background:#FFFFFF; scroll-margin-top:70px; }}
.cs .bh {{ padding:0.7rem 1.1rem; font-weight:800; font-size:1.05rem; color:#FFFFFF; }}
.cs .bh small {{ display:block; font-weight:700; font-size:0.72rem; letter-spacing:0.12em; opacity:0.85; }}
.cs .bb {{ padding:1rem 1.2rem 1.1rem; }}
.cs .cards {{ display:grid; grid-template-columns:repeat(3,1fr); gap:0.8rem; margin:0.4rem 0 0.9rem; }}
.cs .cards.two {{ grid-template-columns:repeat(2,1fr); }}
.cs .cards.four {{ grid-template-columns:repeat(4,1fr); }}
.cs .card {{ background:#FFFFFF; border:1px solid #ECEAF5; border-top:5px solid {LILAC}; border-radius:8px; padding:0.8rem 0.9rem; }}
.cs .card.t-coral {{ border-top-color:{CORAL}; }} .cs .card.t-mint {{ border-top-color:{MINT}; }} .cs .card.t-ink {{ border-top-color:{INK}; }}
.cs .card h4 {{ margin:0 0 0.35rem; font-size:0.98rem; color:{INK}; }}
.cs .card div, .cs .card li {{ font-size:0.9rem; color:#3D3B52; }}
.cs .card ul {{ margin:0; padding-left:1.1rem; }}
.cs table.t {{ width:100%; border-collapse:collapse; margin:0.3rem 0 0.9rem; font-size:0.92rem; }}
.cs table.t th {{ background:{INK}; color:#FFFFFF; text-align:left; padding:0.55rem 0.7rem; }}
.cs table.t td {{ border-bottom:1px solid #EEE; padding:0.55rem 0.7rem; vertical-align:top; color:#1F1E2E; }}
.cs table.t tr:nth-child(even) td {{ background:{PALE}; }}
.cs .note {{ background:#F1EBFF; border-left:5px solid {CORAL}; padding:0.75rem 1rem; border-radius:6px; margin:0.5rem 0 0; color:#3B1A72; }}
.cs .code {{ background:#F7F6FC; border:1px solid #E4DCFA; border-radius:6px; padding:0.6rem 0.8rem; font-family:Menlo,Consolas,monospace; font-size:0.82rem; color:#2A2548; white-space:pre-wrap; margin:0.3rem 0 0.8rem; }}
.cs .lbl {{ font-weight:800; font-size:0.85rem; color:{LILAC}; margin-top:0.4rem; }}
.cs .bars {{ margin:0.4rem 0 0.9rem; }}
.cs .brow {{ display:grid; grid-template-columns:170px 1fr 70px; gap:0.6rem; align-items:center; margin:0.3rem 0; font-size:0.9rem; }}
.cs .btrack {{ background:#ECE6FB; border-radius:6px; height:20px; overflow:hidden; }}
.cs .bfill {{ height:20px; border-radius:6px; background:linear-gradient(90deg,{LILAC},{CORAL}); }}
.cs .flow {{ display:flex; flex-wrap:wrap; gap:0.4rem; align-items:center; margin:0.4rem 0 0.9rem; }}
.cs .step {{ background:{PALE}; border:1px solid #D9CCF8; border-radius:8px; padding:0.45rem 0.7rem; font-weight:700; font-size:0.86rem; color:{INK}; }}
.cs .arr {{ color:{CORAL}; font-weight:800; }}
.cs .pb {{ background:{INK}; border-radius:10px; padding:1rem 1.2rem; color:#FFFFFF; margin:0.3rem 0 0.9rem; }}
.cs .pb b, .cs .pb li, .cs .pb p {{ color:#FFFFFF; }}
.cs .pb a {{ color:#C4B5FD; font-weight:800; text-decoration:none; }}
.cs .footer {{ background:{INK}; color:#D6CCF2; text-align:center; font-size:0.85rem; padding:0.8rem; border-radius:10px; margin-top:0.6rem; }}
.cs .footer a {{ color:#C4B5FD; text-decoration:none; }}
@media (max-width:800px) {{ .cs .kpis, .cs .cards, .cs .cards.four {{ grid-template-columns:repeat(2,1fr); }} .cs .orbs {{ display:none; }} .cs .btitle {{ font-size:1.6rem; }} .cs .brow {{ grid-template-columns:110px 1fr 55px; }} }}
"""


DARK = """
.cs { color:#E5E4E2; }
.cs p, .cs li, .cs div { color:#E5E4E2; }
.cs b, .cs strong { color:#FFFFFF; }
.cs .banner { background:radial-gradient(ellipse at top right,#1A1A1A 0%,#000000 60%); border:1px solid #3B3320; border-bottom:none; }
.cs .tag { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%) !important; color:#1A1200 !important; }
.cs .btitle { color:#FFFFFF; }
.cs .btitle .co { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .bsub { color:#C9C9CC; } .cs .by, .cs .by b { color:#F4F4F6; } .cs .by a { color:#E8C872; }
.cs .stripe { background:linear-gradient(90deg,#AA771C,#FCF6BA,#B38728,#E5E4E2,#C0C0C4,#FBF5B7,#AA771C) !important; height:6px; }
.cs .kpi { background:#0E0E0E; border:1px solid #2A2A2A; border-top:4px solid #BF953F; }
.cs .kpi:nth-child(even) { border-top-color:#C0C0C4; }
.cs .kpi .v { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .kpi:nth-child(even) .v { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .kpi .l { color:#B4B5B9; }
.cs .nav a { color:#111111 !important; font-weight:800; border:none; }
.cs .nav a.c-ink, .cs .nav a.c-lilac { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%); }
.cs .nav a.c-coral, .cs .nav a.c-mint { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); }
.cs .block { background:#0A0A0A; border:1px solid #2B2618; }
.cs .bh, .cs .bh small { color:#111111; }
.cs .bh.c-coral, .cs .bh.c-mint { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); }
.cs .bh.c-ink, .cs .bh.c-lilac { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%); border-bottom:none; }
.cs .card { background:#121212; border:1px solid #2A2A2A; border-top:3px solid #BF953F; }
.cs .card:nth-child(even) { border-top-color:#C0C0C4; }
.cs .card h4 { color:#E8C872; } .cs .card:nth-child(even) h4 { color:#E5E4E2; }
.cs .card div, .cs .card li { color:#D4D4D6; }
.cs table.t thead tr { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); }
.cs table.t th { background:transparent; color:#1A1200; }
.cs table.t td { color:#E5E4E2; border-bottom:1px solid #26231A; background:#0A0A0A; }
.cs table.t tr:nth-child(even) td { background:#141414; }
.cs .note { background:#141109; border-left:4px solid #BF953F; color:#F3E3B0; }
.cs .code { background:#111111; border:1px solid #3A3A3E; color:#E5E4E2; }
.cs .lbl { color:#C0C0C4; }
.cs .step { background:#141414; border:1px solid #BF953F; color:#F4F4F6; } .cs .arr { color:#E8C872; }
.cs .pb { background:#0E0E0E; border:1px solid #C0C0C4; } .cs .pb a { color:#E8C872; }
.cs .footer { background:#000000; border:1px solid #3B3320; color:#B4B5B9; } .cs .footer a { color:#E8C872; }
.cs .orb { opacity:0.95; }
.cs .btitle .pl { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .card h4 { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .card:nth-child(even) h4 { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .lbl { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .stripe { background:linear-gradient(90deg,#AA771C,#FCF6BA,#B38728,#70737A,#FFFFFF,#8D9096,#FBF5B7,#AA771C) !important; }
.cs .kpi:nth-child(even) { border-top-color:#A7A9AE; }
.cs .card:nth-child(even) { border-top-color:#A7A9AE; }
.cs .ctag { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%) !important; color:#111 !important; margin-top:8px; font-size:0.85rem; }
.cs .letter { background:#0D0D0D; border:1px solid #2B2618; border-left:4px solid #BF953F; border-radius:6px; padding:1.1rem 1.3rem; font-family:Georgia,"Times New Roman",serif; font-size:0.95rem; line-height:1.6; color:#E5E4E2; white-space:pre-wrap; margin:0.3rem 0 0.9rem; }
.cs .chartgrid { display:grid; gap:14px; margin:0.6rem 0 1rem; }
.cs .chartgrid.c2 { grid-template-columns:1fr 1fr; } .cs .chartgrid.c1 { grid-template-columns:1fr; }
.cs .chartgrid.c1 svg { max-width:620px; display:block; }
.cs .chart { background:#0E0E0E; border:1px solid #2B2618; border-radius:10px; padding:14px 16px 10px; }
.cs .chart .ct { font-weight:800; font-size:0.98rem; margin-bottom:8px; background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .chart .cs-src { font-size:0.72rem; color:#8D9096; margin-top:6px; }
.cs .stats { display:grid; grid-template-columns:repeat(4,1fr); gap:12px; margin:0.6rem 0 1rem; }
.cs .stat { background:#0E0E0E; border:1px solid #2A2A2A; border-top:3px solid #BF953F; border-radius:10px; padding:14px; }
.cs .stat:nth-child(even) { border-top-color:#A7A9AE; }
.cs .stat .sv { font-size:2rem; font-weight:900; background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .stat:nth-child(even) .sv { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .stat .sl { color:#E5E4E2; font-size:0.86rem; margin-top:2px; } .cs .stat .ss { color:#8D9096; font-size:0.7rem; margin-top:6px; }
@media (max-width:800px) { .cs .chartgrid.c2 { grid-template-columns:1fr; } .cs .stats { grid-template-columns:repeat(2,1fr); } }
.cs .btrack { background:#161616 !important; } .cs .bfill { background:linear-gradient(90deg,#8A6418,#BF953F,#FCF6BA) !important; } .cs .brow { color:#E5E4E2; }
.cs .orb.og { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%) !important; } .cs .orb.op { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%) !important; }
.cs .orb.rg { border-color:#BF953F !important; } .cs .orb.rp { border-color:#C8CACE !important; }
.cs .orbs { width:320px !important; height:230px !important; top:14px !important; right:28px !important; }
.cs .ag-flow { animation:agflow 1.2s linear infinite; }
@keyframes agflow { to { stroke-dashoffset:-18; } }
.cs .ag-orbit { transform-origin:160px 100px; animation:agspin 24s linear infinite; }
@keyframes agspin { to { transform:rotate(360deg); } }
.cs .ag-pulse { transform-origin:160px 100px; animation:agpulse 3s ease-in-out infinite; }
@keyframes agpulse { 0%,100% { opacity:.55; transform:scale(.92); } 50% { opacity:1; transform:scale(1.08); } }
.cs .ag-cap { text-align:center; font-size:.68rem; letter-spacing:.14em; text-transform:uppercase; font-weight:700; color:#C8CACE; margin-top:2px; }
"""
CSS = CSS + DARK.replace("{","{").replace("}","}")

def orb(x, y, d, cls, ring=False):
    s = "border:5px solid;background:transparent;" if ring else ""
    return f'<div class="orb {cls}" style="left:{x}px;top:{y}px;width:{d}px;height:{d}px;{s}"></div>'

ORBS = ("<div class=\"orbs\">"
 '<svg viewBox="0 0 320 210" width="320" height="210" xmlns="http://www.w3.org/2000/svg">'
 '<defs>'
 '<linearGradient id="gG" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#AA771C"/><stop offset=".25" stop-color="#BF953F"/><stop offset=".5" stop-color="#FCF6BA"/><stop offset=".75" stop-color="#B38728"/><stop offset="1" stop-color="#FBF5B7"/></linearGradient>'
 '<linearGradient id="gP" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#70737A"/><stop offset=".3" stop-color="#A7A9AE"/><stop offset=".5" stop-color="#FFFFFF"/><stop offset=".75" stop-color="#8D9096"/><stop offset="1" stop-color="#F2F3F5"/></linearGradient>'
 '<radialGradient id="gGlow"><stop offset="0" stop-color="#FCF6BA" stop-opacity=".45"/><stop offset="1" stop-color="#BF953F" stop-opacity="0"/></radialGradient>'
 '</defs>'
 '<circle cx="160" cy="100" r="62" fill="url(#gGlow)" class="ag-pulse"/>'
 '<circle cx="160" cy="100" r="48" fill="none" stroke="url(#gP)" stroke-width="1" stroke-dasharray="2 6" class="ag-orbit"/>'
 + "".join(f'<line x1="160" y1="100" x2="{x}" y2="{y}" stroke="url(#gG)" stroke-width="1.6" stroke-dasharray="4 5" class="ag-flow"/>' for x,y in [(48,34),(272,34),(298,140),(160,188),(22,140)])
 + "".join(f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="#A7A9AE" stroke-opacity=".35" stroke-width="1"/>' for a,b,c,d in [(48,34),(272,34)] and [(48,34,272,34),(272,34,298,140),(298,140,160,188),(160,188,22,140),(22,140,48,34)])
 + "".join(f'<g><circle cx="{x}" cy="{y}" r="21" fill="url(#gP)" stroke="#000" stroke-width="1.5"/><text x="{x}" y="{y+3}" text-anchor="middle" font-size="7.6" font-weight="800" fill="#111" font-family="Inter,Arial,sans-serif" letter-spacing=".4">{t}</text></g>' for x,y,t in [(48,34,"MAP"),(272,34,"SOURCE"),(298,140,"SCREEN"),(160,188,"ENGAGE"),(22,140,"BRIEF")])
 + '<polygon points="160,68 188,84 188,116 160,132 132,116 132,84" fill="url(#gG)" stroke="#000" stroke-width="2"/>'
 '<text x="160" y="98" text-anchor="middle" font-size="9" font-weight="900" fill="#1A1200" font-family="Inter,Arial,sans-serif" letter-spacing=".6">HUMAN</text>'
 '<text x="160" y="110" text-anchor="middle" font-size="7" font-weight="700" fill="#1A1200" font-family="Inter,Arial,sans-serif">DECIDES</text>'
 '</svg>'
 '<div class="ag-cap">Human-led &middot; agent-powered</div>'
 "</div>")

def table(head, rows):
    h = "".join(f"<th>{c}</th>" for c in head)
    r = "".join("<tr>" + "".join(f"<td>{v}</td>" for v in row) + "</tr>" for row in rows)
    return f'<table class="t"><thead><tr>{h}</tr></thead><tbody>{r}</tbody></table>'

def cards(items, cls=""):
    tc = ["t-lilac", "t-coral", "t-mint", "t-ink"]
    return f'<div class="cards {cls}">' + "".join(
        f'<div class="card {tc[i % 4]}"><h4>{t}</h4><div>{b}</div></div>' for i, (t, b) in enumerate(items)) + "</div>"

def ul(items): return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"
def note(t): return f'<div class="note">{t}</div>'
def p(t): return f"<p>{t}</p>"
def letter(label, t): return f'<div class="lbl">{label}</div><div class="letter">{t}</div>'
def code(label, t): return f'<div class="lbl">{label}</div><div class="code">{t}</div>'
def flow(steps): return '<div class="flow">' + '<span class="arr">→</span>'.join(f'<span class="step">{s}</span>' for s in steps) + "</div>"
def bars(rows): return '<div class="bars">' + "".join(
    f'<div class="brow"><div>{l}</div><div class="btrack"><div class="bfill" style="width:{w}%"></div></div><div><b>{v}</b></div></div>' for l, w, v in rows) + "</div>"

# ---------- charts (pure SVG, gold and platinum) ----------
_GDEF = ('<defs><linearGradient id="cg{n}" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#8A6418"/><stop offset=".45" stop-color="#BF953F"/><stop offset=".8" stop-color="#FCF6BA"/><stop offset="1" stop-color="#D9B45A"/></linearGradient>'
         '<linearGradient id="cp{n}" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#5E6168"/><stop offset=".5" stop-color="#A7A9AE"/><stop offset=".85" stop-color="#FFFFFF"/><stop offset="1" stop-color="#C8CACE"/></linearGradient>'
         '<linearGradient id="hg{n}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8A6418"/><stop offset=".6" stop-color="#BF953F"/><stop offset="1" stop-color="#FCF6BA"/></linearGradient>'
         '<linearGradient id="hp{n}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5E6168"/><stop offset=".6" stop-color="#A7A9AE"/><stop offset="1" stop-color="#F4F4F6"/></linearGradient></defs>')
_cid = [0]
def _n():
    _cid[0] += 1; return _cid[0]
_FONT = 'font-family="Inter,Arial,sans-serif"'

def chart(title, svg, source):
    return (f'<div class="chart"><div class="ct">{title}</div>{svg}'
            f'<div class="cs-src">Source: {source}</div></div>')

def charts(*items, cols=2):
    return f'<div class="chartgrid c{cols}">' + "".join(items) + "</div>"

def vbar(data, unit="", fmt="{:.2f}", dashed_last=False, w=520, h=260):
    n = _n(); pad_l, pad_b, pad_t = 20, 40, 30
    mx = max(v for _, v in data) * 1.15
    bw = (w - pad_l * 2) / len(data)
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" xmlns="http://www.w3.org/2000/svg">', _GDEF.format(n=n)]
    for g in range(1, 4):
        y = pad_t + (h - pad_t - pad_b) * g / 4
        out.append(f'<line x1="{pad_l}" y1="{y:.0f}" x2="{w-pad_l}" y2="{y:.0f}" stroke="#2A2A2A" stroke-width="1"/>')
    for i, (lab, v) in enumerate(data):
        bh = (h - pad_t - pad_b) * v / mx; x = pad_l + i * bw + bw * 0.18; y = h - pad_b - bh
        last = dashed_last and i == len(data) - 1
        fill = f'url(#cp{n})' if last else f'url(#cg{n})'
        dash = ' stroke="#F4F4F6" stroke-dasharray="5 4" stroke-width="1.5" fill-opacity=".55"' if last else ''
        out.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{bw*0.64:.0f}" height="{bh:.0f}" rx="4" fill="{fill}"{dash}/>')
        out.append(f'<text x="{x+bw*0.32:.0f}" y="{y-8:.0f}" text-anchor="middle" font-size="15" font-weight="800" fill="#F4F4F6" {_FONT}>{unit}{fmt.format(v)}</text>')
        out.append(f'<text x="{x+bw*0.32:.0f}" y="{h-pad_b+20:.0f}" text-anchor="middle" font-size="12.5" fill="#B4B5B9" {_FONT}>{lab}</text>')
    out.append(f'<line x1="{pad_l}" y1="{h-pad_b}" x2="{w-pad_l}" y2="{h-pad_b}" stroke="#55565B"/>')
    return "".join(out) + "</svg>"

def hbar(data, suffix="", w=520, row=40, label_w=190):
    n = _n(); h = row * len(data) + 10; mx = max(v for _, v, *_ in data) * 1.08
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" xmlns="http://www.w3.org/2000/svg">', _GDEF.format(n=n)]
    for i, d in enumerate(data):
        lab, v = d[0], d[1]; plat = len(d) > 2 and d[2]
        y = 6 + i * row; bw = (w - label_w - 60) * v / mx
        out.append(f'<text x="0" y="{y+row*0.55:.0f}" font-size="12.5" fill="#E5E4E2" {_FONT}>{lab}</text>')
        out.append(f'<rect x="{label_w}" y="{y+6}" width="{w-label_w-60}" height="{row-16}" rx="4" fill="#161616"/>')
        out.append(f'<rect x="{label_w}" y="{y+6}" width="{bw:.0f}" height="{row-16}" rx="4" fill="url(#{"hp" if plat else "hg"}{n})"/>')
        out.append(f'<text x="{label_w+bw+8:.0f}" y="{y+row*0.6:.0f}" font-size="14" font-weight="800" fill="#F4F4F6" {_FONT}>{v:g}{suffix}</text>')
    return "".join(out) + "</svg>"

def growth_line(start_year, start_val, end_year, end_val, unit="$", suffix="bn", w=520, h=260):
    n = _n(); yrs = list(range(start_year, end_year + 1)); k = len(yrs) - 1
    r = (end_val / start_val) ** (1 / k)
    vals = [start_val * r ** i for i in range(k + 1)]
    pad_l, pad_r, pad_t, pad_b = 30, 30, 34, 36; mx = end_val * 1.12
    X = lambda i: pad_l + (w - pad_l - pad_r) * i / k
    Y = lambda v: h - pad_b - (h - pad_t - pad_b) * v / mx
    pts = " ".join(f"{X(i):.0f},{Y(v):.0f}" for i, v in enumerate(vals))
    area = f"{X(0):.0f},{h-pad_b} " + pts + f" {X(k):.0f},{h-pad_b}"
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" xmlns="http://www.w3.org/2000/svg">', _GDEF.format(n=n),
           f'<polygon points="{area}" fill="url(#cg{n})" fill-opacity=".22"/>',
           f'<polyline points="{pts}" fill="none" stroke="url(#hg{n})" stroke-width="3.5"/>']
    for i, v in enumerate(vals):
        out.append(f'<circle cx="{X(i):.0f}" cy="{Y(v):.0f}" r="4" fill="#FCF6BA"/>')
        out.append(f'<text x="{X(i):.0f}" y="{h-pad_b+20}" text-anchor="middle" font-size="12" fill="#B4B5B9" {_FONT}>{yrs[i]}</text>')
    for i in (0, k):
        out.append(f'<text x="{X(i):.0f}" y="{Y(vals[i])-12:.0f}" text-anchor="{'start' if i == 0 else 'end'}" font-size="15" font-weight="800" fill="#F4F4F6" {_FONT}>{unit}{vals[i]:.1f}{suffix}</text>')
    out.append(f'<line x1="{pad_l}" y1="{h-pad_b}" x2="{w-pad_r}" y2="{h-pad_b}" stroke="#55565B"/>')
    return "".join(out) + "</svg>"

def donut(parts, centre, sub, w=520, h=260):
    n = _n(); import math
    cx, cy, r, sw = 130, 130, 88, 34; tot = sum(v for _, v in parts); a = -math.pi / 2
    cols = [f"url(#cg{n})", f"url(#cp{n})", "#8A6418", "#70737A"]
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" xmlns="http://www.w3.org/2000/svg">', _GDEF.format(n=n)]
    for i, (lab, v) in enumerate(parts):
        b = a + 2 * math.pi * v / tot
        x1, y1, x2, y2 = cx + r * math.cos(a), cy + r * math.sin(a), cx + r * math.cos(b), cy + r * math.sin(b)
        big = 1 if b - a > math.pi else 0
        out.append(f'<path d="M{x1:.1f},{y1:.1f} A{r},{r} 0 {big} 1 {x2:.1f},{y2:.1f}" fill="none" stroke="{cols[i%4]}" stroke-width="{sw}"/>')
        ly = 80 + i * 56
        out.append(f'<rect x="270" y="{ly}" width="16" height="16" rx="3" fill="{cols[i%4]}"/>')
        out.append(f'<text x="296" y="{ly+13}" font-size="13" fill="#E5E4E2" {_FONT}>{lab}</text>')
        out.append(f'<text x="296" y="{ly+34}" font-size="17" font-weight="800" fill="#F4F4F6" {_FONT}>{v:g}%</text>')
        a = b
    out.append(f'<text x="{cx}" y="{cy+2}" text-anchor="middle" font-size="22" font-weight="900" fill="#F4F4F6" {_FONT}>{centre}</text>')
    out.append(f'<text x="{cx}" y="{cy+22}" text-anchor="middle" font-size="11" fill="#B4B5B9" {_FONT}>{sub}</text>')
    return "".join(out) + "</svg>"

def stats(items):
    return '<div class="stats">' + "".join(
        f'<div class="stat"><div class="sv">{v}</div><div class="sl">{l}</div><div class="ss">{s}</div></div>' for v, l, s in items) + "</div>"



BANNER = (
    '<div class="banner">' + ORBS +
    '<span class="tag">Prepared for Talentful · Senior Technical Recruiter (6-month FTC)</span><br>'
    '<span class="tag ctag">Embedded talent partner · Engineering hiring · UK &amp; EMEA</span>'
    '<div class="btitle"><span class="pl">Technical recruitment</span>, embedded with a <span class="co">global technology leader</span></div>'
    '<div class="bsub">How I would run end-to-end engineering hiring inside one of the world\'s largest technology companies: senior stakeholder partnership, a tight working model with technical sourcers, hiring events, a great candidate experience and confident offer and close</div>'
    '<div class="by"><b>Adam Baig</b> · Senior Technical Recruiter · London · '
    '<a href="https://www.linkedin.com/in/adambaiguk">LinkedIn</a> · <a href="https://peachbox-demo.streamlit.app">PeachBox. demo</a> · <a href="https://github.com/SkynetAI-Labs">GitHub</a></div>'
    '</div><div class="stripe"></div>')

KPIS = '<div class="kpis">' + "".join(
    f'<div class="kpi"><div class="v">{v}</div><div class="l">{l}</div></div>' for v, l in [
        ("75%", "Fill rate across my searches"), ("90–95%", "Offers accepted"),
        ("10–15", "Live roles managed at once"), ("16", "Hands-on cloud, DevSecOps and AI labs")]) + "</div>"

S = []

S.append(("Executive summary", p("This plan shows how I would deliver technical hiring as a Senior Technical Recruiter embedded with one of Talentful's largest technology clients: how I would partner with engineering leaders, work with technical sourcers to build diverse pipelines, run hiring events, keep candidates engaged through demanding interview loops, and close offers in a competitive market.")
 + cards([
    ("The opportunity", "UK employers are growing technical teams again, with the strongest demand for cyber security, AI and cloud skills."),
    ("The challenge", "The best engineers are employed, well paid and approached constantly. Long interview loops and slow feedback lose them."),
    ("The plan", "Calibrated briefs, a clear working rhythm with sourcers, structured interview loops, hiring events that build pipeline, and offers closed with care."),
 ])
 + stats([
    ("Week 1", "Calibrated briefs", "Scorecards agreed with each engineering leader"),
    ("Daily", "Sourcer sync", "Shared priorities, feedback and pipeline targets"),
    ("24 hrs", "Feedback turnaround", "Chased after every interview stage"),
    ("90%+", "Offer-accept target", "Motivation and expectations tested from the first call"),
 ])))

S.append(("The brief", p(
    "<b>The scenario.</b> I am embedded with one of the largest technology companies in the world through Talentful, working as part of their talent team with their brand, tools and hiring bar. "
    "I own end-to-end recruitment for a portfolio of engineering roles, partner with senior engineering leaders, work alongside technical sourcers to build diverse pipelines, host hiring events and manage offers through to acceptance. "
    "This plan uses public information only. No real candidates or client data are used.")
 + cards([
    ("Roles in scope", ul(["Software Engineers (backend, frontend, full stack)", "Site Reliability and Platform Engineers", "Data and Machine Learning Engineers", "Security Engineers", "Engineering Managers"])),
    ("My role", ul(["Intake, calibration and scorecards", "Directing and calibrating technical sourcers", "Interview loops and hiring events", "Offer and close"])),
    ("How success is measured", ul(["Hires against plan and time to hire", "Pipeline diversity and quality", "Offer-accept rate", "Hiring manager and candidate satisfaction"])),
 ]) + note("Embedded means working as part of the client's own team: their brand, their ATS, their hiring bar. I represent the client to every candidate.")))

S.append(("Who Talentful is", p("Talentful was founded in 2015 and brings together experienced talent leaders who embed alongside in-house teams. Through a flexible, subscription-based model it provides strategic and operational support, from executive hiring and workforce planning to improving talent processes, employer brand and building inclusive, high-performing organisations. It works with global innovators including Alphabet, Microsoft, Pinterest, Atlassian, Expedia, Instacart and Miro, with a team across Europe and the US.")
 + flow(["2015 · Founded", "Embedded model, one client at a time", "Subscription-based partnership", "Europe and US team", "Talent as a business advantage"])
 + table(["Item", "Detail"], [
    ["Model", "Embedded talent partners working inside one client at a time, culturally and professionally"],
    ["Services", "End-to-end recruitment, executive hiring, workforce planning, talent process improvement and employer brand"],
    ["Clients", "Fast-scaling technology companies, including Alphabet, Microsoft, Pinterest, Atlassian, Expedia, Instacart and Miro"],
    ["Mission", "Help every company it works with grow to its highest potential, turning recruitment into a driver of business value"],
 ])
 + note("What this means for the role: Talentful is measured on outcomes, not CVs sent. A Senior Technical Recruiter earns trust by raising the quality of hiring decisions, not just the number of interviews.")))

S.append(("Market and demand: technical hiring in the UK", p("Demand for technical talent is rising again, and it is concentrated in specialist skills where supply is tight.")
 + stats([
    ("47%", "of UK employers plan to grow permanent tech teams before the end of 2026", "Robert Half, September 2026"),
    ("+41.8%", "Year-on-year growth in AI-related UK tech vacancies", "APSCo, CV-Library and Lightcast, 2026"),
    ("£95k", "Median advertised Software Engineer salary in the City of London", "ITJobsWatch, 6 months to June 2026"),
    ("145,900", "People in the UK cyber security workforce, up 2%", "DSIT, Cyber security skills in the UK labour market 2026"),
 ])
 + charts(
    chart("Top skills UK employers are seeking (%)", hbar([("Cyber security", 54), ("Agentic AI use", 50, True), ("Generative AI", 48), ("Cloud", 44), ("Business intelligence", 44, True)], suffix="%", label_w=180), "Robert Half research, September 2026"),
    chart("UK tech vacancies advertised, Q2 2026 (000s)", vbar([("All UK", 126.9), ("London", 33.3)], fmt="{:.1f}"), "APSCo, CV-Library and Lightcast, Q2 2026"),
 )
 + note("The recruiting implication: strong engineers have options. Speed, a respectful process and a credible recruiter who understands the work are what win them.")))

S.append(("Roles in scope and what great looks like", table(["Role", "Where they sit today", "Signals I look for"], [
    ["Backend / Full-stack Software Engineer", "Large tech, cloud and SaaS, fintech", "Systems they designed and shipped, scale handled, code quality, ownership"],
    ["Site Reliability / Platform Engineer", "Cloud providers, high-traffic platforms", "Kubernetes, infrastructure as code, observability, incident ownership"],
    ["Data Engineer", "Data platforms, fintech, marketplaces", "Pipelines at scale, data modelling, Spark or streaming, data quality"],
    ["Machine Learning Engineer", "AI-native companies, large tech research and product teams", "Models taken to production, evaluation, MLOps, applied impact"],
    ["Security Engineer", "Security vendors, cloud providers, regulated industries", "Cloud security, threat detection, secure SDLC, incident response"],
    ["Engineering Manager", "Scaling product and platform teams", "Teams built and developed, delivery record, hiring and retention"],
 ])))

S.append(("Intake, calibration and scorecards", p("Every search starts with a structured intake with the engineering leader, so the team, the sourcers and I share one definition of great.")
 + table(["Question", "Why it matters"], [
    ["What will this engineer own in their first six months?", "Sets the scorecard and the signals sourcers look for"],
    ["Which skills are essential, and which can be learned here?", "Keeps the search wide enough to fill"],
    ["What does the interview loop test, and who is on it?", "Avoids repeated or missing assessments"],
    ["Which companies and backgrounds have worked well before?", "Builds the target-company map"],
    ["What is the compensation range and level?", "Prevents late-stage surprises at offer"],
 ]) + p("<b>Calibration loop.</b> In week one the sourcers and I share five profiles for quick yes, no and why feedback, then refine until at least four in five are a yes.")))

S.append(("Target-company and talent map", p("Where strong engineers sit today, and how I would approach each group. Indicative, and always checked against Talentful's client list and the client's own non-solicit rules before any approach.")
 + table(["Tier", "Target companies", "Titles to approach", "Approach and watch-outs"], [
    ["1. Large tech and cloud", "Amazon and AWS, Meta, Apple, Oracle, Salesforce, IBM, Bloomberg", "Software, SRE, data and security engineers; engineering managers", "Scale and process experience. Lead with scope, impact and the team"],
    ["2. Data, AI and security platforms", "Databricks, Snowflake, Datadog, Cloudflare, CrowdStrike, Elastic, MongoDB", "Platform, data, security and backend engineers", "Highly sought after. Expect counter-offers; move quickly"],
    ["3. UK fintech", "Revolut, Monzo, Wise, Checkout.com, Stripe, GoCardless", "Backend, platform and security engineers", "Strong engineering cultures and London talent; regulated, high-scale systems"],
    ["4. AI-native companies", "ElevenLabs, Synthesia, Wayve, PolyAI, Cohere, Mistral AI", "ML engineers, research engineers, backend engineers", "Hands-on AI builders. Check appetite for a large organisation"],
    ["5. Trading and quantitative technology", "G-Research, XTX Markets, Jane Street, Citadel Securities", "Low-latency, systems and data engineers", "Top technical bar and high pay; target selectively"],
    ["6. Step-up talent", "Strong engineers across tiers 1 to 5", "Mid-level engineers ready for senior scope", "Ready for the next level. Higher acceptance and strong first-year performance"],
 ])
 + charts(chart("Target companies mapped by tier", hbar([("Large tech and cloud", 7), ("Data, AI and security", 7, True), ("UK fintech", 6), ("AI-native", 6, True), ("Trading technology", 4)], label_w=200), "Target map in this plan; validated with live market data before any approach"), cols=1)
 + table(["Market", "Hubs", "Why it matters"], [
    ["UK · phase 1", "London, Cambridge, Manchester, Edinburgh, Bristol", "London accounts for most of the UK tech sector, the largest in Europe; Cambridge for AI and research talent"],
    ["EMEA · phase 2", "Dublin, Amsterdam, Berlin, Zurich", "Large engineering hubs for global technology companies"],
 ])
 + cards([
    ("Off-limits first", "Talentful's own clients, including Alphabet, Microsoft, Pinterest, Atlassian, Expedia, Instacart and Miro, are never targeted, and every firm is checked against the client's non-solicit agreements."),
    ("Diverse slates", "Target lists and channels deliberately cover a wide range of backgrounds, so shortlists reflect the full talent pool."),
    ("Location and rights to work", "Location, hybrid expectations and right to work confirmed at the first call."),
 ])))

S.append(("Partnering with technical sourcers", p("Technical sourcers find and engage the talent; I own the process, the hiring manager relationship and the close. A clear working model keeps everyone fast and aligned.")
 + table(["Area", "Recruiter (me)", "Technical sourcer"], [
    ["Brief", "Run intake, write the scorecard, set priorities", "Join intake, propose search approach and target companies"],
    ["Calibration", "Gather hiring manager feedback, refine the profile", "Adjust searches and messaging the same day"],
    ["Outreach", "Review and improve messaging; step in for senior candidates", "Run personalised outreach across channels"],
    ["Pipeline", "Screen, manage interview loops, keep candidates warm", "Hand over interested candidates with notes"],
    ["Diversity", "Track slate diversity and challenge narrow criteria", "Source from diverse channels and communities"],
    ["Rhythm", "Daily 15-minute sync; weekly review with the hiring manager", "Share weekly sourcing metrics by channel"],
 ])
 + code("Example sourcer brief · LinkedIn Recruiter · Senior Backend Engineer",
   '("software engineer" OR "backend engineer" OR "platform engineer") AND (Go OR Java OR Python OR Rust)\nAND ("distributed systems" OR microservices OR "high scale" OR Kubernetes)\nNOT (recruiter OR "talent acquisition" OR intern)')
 + code("Example sourcer brief · GitHub X-ray · Machine Learning Engineer",
   'site:github.com ("machine learning" OR MLOps OR "model serving") (PyTorch OR TensorFlow) (London OR Cambridge OR UK)')
 + note("My own hands-on work in cloud, DevSecOps and AI means I can review a search string, a GitHub profile or a technical CV with a sourcer and give useful feedback.")))

S.append(("Hosting hiring events", p("Events build pipeline, strengthen employer brand and speed up hiring. I would run three formats, depending on the need.")
 + table(["Format", "Purpose", "What I own"], [
    ["Engineering meetup or tech talk", "Brand and long-term pipeline", "Speakers, invitations, attendee follow-up and talent pool"],
    ["Hiring day", "Fast decisions for one team", "Shortlist, interview schedule, panel briefing, same-day debrief"],
    ["Diversity-focused event", "Reach under-represented engineers", "Community partners, accessible format, follow-up plan"],
 ])
 + flow(["4 weeks · Agree goals and format", "3 weeks · Invite and shortlist", "1 week · Brief interviewers", "Day · Run and debrief", "48 hrs · Decisions and feedback"])
 + note("I have organised assessment and interview days and mobilised around 170 people onto international projects at short notice, so I know how to run events where every detail matters.")))

S.append(("Interview loops and candidate experience", p("Engineers judge the company by the interview process. I keep it clear, fair and fast.")
 + flow(["Recruiter screen", "Technical screen", "Technical interviews", "Team and values", "Debrief", "Offer"])
 + cards([
    ("No black holes", "Every candidate hears back within 48 hours, including a clear no with useful feedback."),
    ("Ready to perform", "Each candidate gets a prep guide: who they'll meet, what each stage tests and how to prepare."),
    ("Respect their time", "Interviews grouped where possible, flexible slots and same-day rescheduling."),
    ("Fair and accessible", "Structured questions and scorecards; adjustments offered to every candidate."),
    ("Honest from the start", "Team, scope, level and pay range shared early."),
    ("Close the loop", "Candidate feedback gathered and acted on every month."),
 ])))

S.append(("Offer and close", p("Strong engineers often hold several offers. Closing starts at the first call, not at the offer.")
 + table(["Stage", "What I do"], [
    ["First call", "Understand motivation, timelines, other processes and compensation expectations"],
    ["During the loop", "Keep in touch after every stage; flag risks early to the hiring manager"],
    ["Before the offer", "Pre-close: confirm what would make them say yes, and the decision timeline"],
    ["Offer", "Present it personally, explain the full package clearly, and agree next steps"],
    ["Counter-offers", "Prepare the candidate for it; come back to their reasons for moving"],
    ["Acceptance to start", "Stay in touch through notice period and hand over to onboarding"],
 ])
 + note("90–95% of the offers I have managed were accepted, by testing motivation and expectations from the first conversation.")))

S.append(("Raising the value of good talent practice", p("Part of the role is helping senior stakeholders hire better, not just faster.")
 + cards([
    ("Structured interviews", "Agreed scorecards and question banks, so every candidate is assessed on the same criteria."),
    ("Interviewer readiness", "Short briefings for panels on the scorecard, candidate experience and fair assessment."),
    ("Data-led conversations", "Funnel, pass-through and time-in-stage data used to fix bottlenecks with the hiring manager."),
    ("Market reality", "Pay, competitor activity and talent supply shared so plans are realistic."),
 ], "two")))

S.append(("Data-led pushback", p("Good talent partners challenge, not just take orders. When a brief or a habit puts hiring at risk, I bring evidence and a recommendation, not an opinion.")
 + table(["Situation", "Evidence I bring", "What I recommend"], [
    ["A brief with too many must-haves", "Talent map showing how few people meet every criterion", "Separate must-haves from nice-to-haves; open adjacent companies or step-up talent"],
    ["Pay below the market", "Salary benchmarks and competing offers seen in the pipeline", "Adjust the band or the level before candidates are lost late"],
    ["Too many interview stages or slow feedback", "Time-in-stage and drop-out data from the funnel", "Combine stages and agree a 24-hour feedback rule"],
    ["One source of hire", "Source-of-hire and slate diversity data", "Add referrals, events and community channels"],
 ])
 + note("A real example: on the Ichthys LNG project, engineering leads wanted hyper-niche local hires. I used talent mapping to show how scarce that profile was, widened the brief, and the critical roles were filled on time.")))

S.append(("Reporting and pipeline metrics", p("An example month for a Backend Engineer search, shared with the hiring manager and Talentful lead.")
 + bars([("Profiles sourced", 100, "200"), ("Approached", 60, "120"), ("Interested", 15, "30"),
         ("Recruiter screens", 11, "22"), ("Onsite or final loop", 5, "9"), ("Offers", 1, "2"), ("Hires", 1, "2")])
 + table(["Weekly", "Monthly"], [
    ["Pipeline by role and stage", "Time to hire and time in stage"],
    ["Interview feedback turnaround", "Source of hire and slate diversity"],
    ["Risks and blockers", "Offer-accept rate and candidate satisfaction"],
 ])
 + note("Knowing my numbers: if reply rates drop, I change the message or the target list; if hiring manager approval drops, I go back to calibration; if candidates stall between stages, I fix the loop. Every stage, note and decision is recorded accurately in the client's ATS, so the reporting can be trusted.")))

S.append(("PeachBox.: applied AI in sourcing", '<div class="pb">' + p("<b>PeachBox.</b> is the AI recruitment platform I designed and built. It turns a plain-English brief into a ranked shortlist, explains why each person matches, and drafts outreach that I approve before anything is sent.")
 + ul(["Brief to ranked shortlist with a \"why this match\" panel",
       "Outreach drafts personalised from each profile, recruiter in control",
       "Six-stage pipeline with conversion by stage and channel",
       "UK GDPR consent records built in"])
 + p('Watch the demo: <a href="https://peachbox-demo.streamlit.app">peachbox-demo.streamlit.app</a>') + "</div>"
 + note("Inside a client I would always use the client's approved tools and data rules. AI speeds up research, mapping and outreach drafts; I check every shortlist and message before it is sent.")))

S.append(("First 30-day plan", table(["When", "What I deliver"], [
    ["Week 1", "Learn the client's teams, tools and hiring bar; intake for every role; agree working rhythm with sourcers"],
    ["Week 2", "Scorecards and target maps finalised; calibration profiles reviewed; outreach live"],
    ["Week 3", "Interview loops running; candidate prep guides in place; first weekly report"],
    ["Week 4", "Review conversion by stage; plan the first hiring event; refresh searches and messaging"],
 ])))

S.append(("Summary of fit", cards([
    ("Technical recruitment", "IT and technical recruitment across five countries, plus IT, engineering and technical specialist hiring for international clients."),
    ("Technical fluency", "16 hands-on cloud, DevSecOps and AI labs, and Google AI, Cloud and Cybersecurity certificates, so I understand the work engineers do."),
    ("Senior stakeholders", "Trusted partner to VPs, Managing Directors and senior project leaders, including director and C-suite searches."),
    ("End-to-end delivery", "10–15 live roles at once, a 75% fill rate and a typical one-to-two-week time to fill."),
    ("Offer and close", "90–95% of the offers I have managed were accepted."),
    ("Events and organisation", "Assessment and interview days, and around 170 people mobilised at short notice."),
], "two")))

def nav():
    return '<div class="nav">' + "".join(
        f'<a href="#s{i+1}" class="c-{COLS[i % 4]}">{i+1:02d} {t}</a>' for i, (t, _) in enumerate(S)) + "</div>"

def block(i):
    t, body = S[i]
    return (f'<div class="block" id="s{i+1}"><div class="bh c-{COLS[i % 4]}">'
            f'<small>SECTION {i+1:02d}</small>{t}</div><div class="bb">{body}</div></div>')

FOOTER = ('<div class="footer">Prepared by Adam Baig for Talentful (Senior Technical Recruiter, 6-month FTC) · London, UK · Built on public information only · '
          '<a href="https://peachbox-demo.streamlit.app">PeachBox. demo</a></div>')

def full_html():
    return BANNER + KPIS + nav() + "".join(block(i) for i in range(len(S))) + FOOTER
