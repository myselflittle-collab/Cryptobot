"""Shared CSS, icons, coin glyphs and SVG charts for the CryptoBot screens and boards."""
from data import *

C = dict(bg="#0B1018", s1="#141E2C", s2="#1B2738", line="#253347", ice="#E9EFF8", mute="#8C9AB0",
         dim="#74839A", blue="#5B9DFF", teal="#35D4B0", red="#FF6B78", amber="#F5B94A")

FONTS = "".join(
    f"@font-face{{font-family:'{fam}';font-weight:{w};src:url(fonts/{f}-latin-{w}-normal.woff2) format('woff2')}}"
    for fam, f in (("Plex", "ibm-plex-sans"), ("PlexMono", "ibm-plex-mono")) for w in (400, 500, 600, 700))

BASE_CSS = FONTS + f"""
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:#05080d;font-family:Plex,sans-serif;color:{C['ice']};-webkit-font-smoothing:antialiased}}
.m{{font-family:PlexMono,monospace;font-variant-numeric:tabular-nums;letter-spacing:-.01em}}
.up{{color:{C['teal']}}} .dn{{color:{C['red']}}} .mu{{color:{C['mute']}}} .dim{{color:{C['dim']}}} .bl{{color:{C['blue']}}}
/* ---------- phone screen ---------- */
.screen{{width:390px;height:844px;background:{C['bg']};position:relative;overflow:hidden;display:flex;flex-direction:column}}
.sb{{height:47px;flex:none;display:flex;align-items:center;justify-content:space-between;padding:6px 26px 0 34px;font:600 15px Plex}}
.sb i{{display:flex;gap:6px;align-items:center}}
.top{{display:flex;align-items:center;justify-content:space-between;padding:6px 18px 10px}}
.top h1{{font:600 22px Plex;letter-spacing:-.01em}}
.top .sub{{font:400 12px Plex;color:{C['mute']};margin-top:2px}}
.ib{{width:36px;height:36px;border-radius:10px;background:{C['s1']};display:grid;place-items:center;position:relative}}
.ib .dot{{position:absolute;top:8px;right:8px;width:7px;height:7px;border-radius:50%;background:{C['red']};border:1.5px solid {C['s1']}}}
.body{{flex:1;overflow:hidden;padding:0 16px;display:flex;flex-direction:column;gap:12px}}
.card{{background:{C['s1']};border:1px solid {C['line']};border-radius:14px;padding:14px}}
.row{{display:flex;align-items:center;justify-content:space-between;gap:10px}}
.lab{{font:500 11px Plex;color:{C['mute']};letter-spacing:.06em;text-transform:uppercase}}
.chip{{display:inline-flex;align-items:center;gap:5px;font:500 11.5px Plex;padding:5px 9px;border-radius:7px;background:{C['s2']};color:{C['ice']};white-space:nowrap}}
.chip.on{{background:{C['blue']};color:#06101f}}
.chip.t{{background:rgba(53,212,176,.12);color:{C['teal']}}} .chip.r{{background:rgba(255,107,120,.12);color:{C['red']}}}
.chip.a{{background:rgba(245,185,74,.13);color:{C['amber']}}} .chip.b{{background:rgba(91,157,255,.14);color:{C['blue']}}}
.mode{{font:600 10px PlexMono;letter-spacing:.08em;padding:3px 7px;border-radius:5px;border:1px solid}}
.mode.live{{color:{C['teal']};border-color:rgba(53,212,176,.4)}} .mode.paper{{color:{C['amber']};border-color:rgba(245,185,74,.45)}}
.btn{{height:48px;border-radius:12px;display:flex;align-items:center;justify-content:center;gap:8px;font:600 15px Plex;background:{C['blue']};color:#06101f}}
.btn.g{{background:{C['s2']};color:{C['ice']}}} .btn.r{{background:{C['red']};color:#1d0609}} .btn.o{{background:transparent;border:1px solid {C['line']};color:{C['ice']}}}
.seg{{display:flex;background:{C['s1']};border-radius:10px;padding:3px;gap:2px}}
.seg span{{flex:1;text-align:center;font:500 12.5px Plex;padding:7px 0;border-radius:8px;color:{C['mute']}}}
.seg span.on{{background:{C['s2']};color:{C['ice']}}}
.tabs{{display:flex;gap:18px;border-bottom:1px solid {C['line']};font:500 13.5px Plex;color:{C['mute']}}}
.tabs span{{padding:0 0 9px}} .tabs span.on{{color:{C['ice']};box-shadow:inset 0 -2px {C['blue']}}}
.li{{display:flex;align-items:center;gap:11px;padding:11px 0;border-bottom:1px solid {C['line']}}}
.li:last-child{{border-bottom:0}}
.coin{{flex:none;border-radius:50%;display:grid;place-items:center;font:700 13px Plex;color:#0b1018}}
.nav{{height:84px;flex:none;border-top:1px solid {C['line']};background:#0d131d;display:flex;justify-content:space-around;padding:9px 6px 0}}
.nav div{{display:flex;flex-direction:column;align-items:center;gap:4px;font:500 10.5px Plex;color:{C['dim']};width:64px}}
.nav div.on{{color:{C['ice']}}} .nav div.on svg{{stroke:{C['blue']}}}
.home{{position:absolute;bottom:8px;left:50%;transform:translateX(-50%);width:134px;height:5px;border-radius:3px;background:#e9eff8cc}}
.kv{{display:flex;justify-content:space-between;font:400 13px Plex;padding:7px 0;border-bottom:1px dashed {C['line']}}}
.kv:last-child{{border-bottom:0}} .kv b{{font:500 13px PlexMono;font-variant-numeric:tabular-nums}}
.field{{background:{C['s1']};border:1px solid {C['line']};border-radius:11px;padding:10px 12px}}
.field .lab{{font-size:10.5px}} .field .v{{font:500 16px PlexMono;margin-top:3px;display:flex;justify-content:space-between;align-items:center}}
.field.f{{border-color:{C['blue']};box-shadow:0 0 0 3px rgba(91,157,255,.15)}}
.note{{display:flex;gap:9px;font:400 12px/1.45 Plex;color:{C['mute']};padding:10px 12px;border-radius:11px;background:rgba(91,157,255,.07);border:1px solid rgba(91,157,255,.2)}}
.note.w{{background:rgba(245,185,74,.07);border-color:rgba(245,185,74,.25)}} .note.e{{background:rgba(255,107,120,.07);border-color:rgba(255,107,120,.28)}}
.bar{{height:6px;border-radius:3px;background:{C['s2']};overflow:hidden;display:flex}}
.toggle{{width:40px;height:24px;border-radius:12px;background:{C['s2']};position:relative;flex:none}}
.toggle::after{{content:'';position:absolute;top:3px;left:3px;width:18px;height:18px;border-radius:50%;background:{C['mute']}}}
.toggle.on{{background:{C['blue']}}} .toggle.on::after{{left:19px;background:#06101f}}
"""

_I = {
 "home": '<path d="M4 11l8-7 8 7v9h-5v-6H9v6H4z"/>',
 "chart": '<path d="M4 20V4M4 20h16M8 16v-5M12 16V8M16 16v-3"/>',
 "bot": '<rect x="5" y="8" width="14" height="11" rx="3"/><path d="M12 4v4M9 13h.01M15 13h.01M9.5 16.5h5"/>',
 "swap": '<path d="M7 7h12l-3-3M17 17H5l3 3"/>',
 "user": '<circle cx="12" cy="8" r="4"/><path d="M4 20c1.5-4 4.5-6 8-6s6.5 2 8 6"/>',
 "bell": '<path d="M6 16V11a6 6 0 1112 0v5l2 2H4zM10 20h4"/>',
 "search": '<circle cx="11" cy="11" r="6"/><path d="M20 20l-4.5-4.5"/>',
 "back": '<path d="M15 5l-7 7 7 7"/>', "chev": '<path d="M9 5l7 7-7 7"/>', "down": '<path d="M6 9l6 6 6-6"/>',
 "shield": '<path d="M12 3l7 3v6c0 4.5-3 7.5-7 9-4-1.5-7-4.5-7-9V6z"/><path d="M9 12l2 2 4-4"/>',
 "pause": '<path d="M9 6v12M15 6v12"/>', "play": '<path d="M8 5l11 7-11 7z"/>', "stop": '<rect x="6" y="6" width="12" height="12" rx="2"/>',
 "plus": '<path d="M12 5v14M5 12h14"/>', "filter": '<path d="M4 6h16M7 12h10M10 18h4"/>',
 "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5h.01"/>',
 "alert": '<path d="M12 4l9 16H3z"/><path d="M12 10v4M12 17h.01"/>',
 "wifi": '<path d="M2 9a15 15 0 0120 0M5 13a10 10 0 0114 0M8.5 16.5a5 5 0 017 0M12 20h.01"/><path d="M3 3l18 18"/>',
 "key": '<circle cx="8" cy="15" r="4"/><path d="M11 12l8-8M16 7l3 3"/>',
 "check": '<path d="M5 12l5 5 9-10"/>', "x": '<path d="M6 6l12 12M18 6L6 18"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "gear": '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M2 12h3M19 12h3M4.9 19.1L7 17M17 7l2.1-2.1"/>',
 "grid": '<path d="M4 7h16M4 12h16M4 17h16"/><path d="M8 4v16M16 4v16" opacity=".45"/>',
 "dca": '<path d="M4 18l4-3 4 2 4-5 4-2"/><circle cx="8" cy="15" r="1.4"/><circle cx="12" cy="17" r="1.4"/><circle cx="16" cy="12" r="1.4"/>',
 "signal": '<path d="M4 16l4-6 4 4 5-8 3 4"/><path d="M17 6h3v3"/>',
 "lock": '<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 018 0v3"/>',
 "bolt": '<path d="M13 3L5 13h6l-1 8 8-10h-6z"/>', "eye": '<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
 "doc": '<path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h6"/>', "star": '<path d="M12 4l2.5 5.2 5.7.8-4.1 4 1 5.7L12 17l-5.1 2.7 1-5.7-4.1-4 5.7-.8z"/>',
 "flask": '<path d="M9 3h6M10 3v6l-5 9a2 2 0 002 3h10a2 2 0 002-3l-5-9V3"/><path d="M7.5 15h9"/>',
}
def ic(name, s=20, c="currentColor", w=1.8):
    return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round">{_I[name]}</svg>'

def coin(sym, s=34):
    col, g = COIN[sym]
    return f'<div class="coin" style="width:{s}px;height:{s}px;background:{col};font-size:{s*.42:.0f}px">{g}</div>'

def statusbar():
    sig = '<svg width="18" height="12" viewBox="0 0 18 12" fill="#E9EFF8"><rect x="0" y="8" width="3" height="4" rx="1"/><rect x="5" y="5.5" width="3" height="6.5" rx="1"/><rect x="10" y="3" width="3" height="9" rx="1"/><rect x="15" y="0" width="3" height="12" rx="1"/></svg>'
    wifi = '<svg width="16" height="12" viewBox="0 0 16 12" fill="#E9EFF8"><path d="M8 12l2.6-3.2a4 4 0 00-5.2 0zM8 6a7 7 0 014.5 1.7l1.6-2A9.6 9.6 0 008 3.4 9.6 9.6 0 001.9 5.7l1.6 2A7 7 0 018 6zm0-6A13 13 0 000 2.9l1.6 2A10.4 10.4 0 018 2.6c2.4 0 4.6.8 6.4 2.3l1.6-2A13 13 0 008 0z"/></svg>'
    bat = '<svg width="27" height="13" viewBox="0 0 27 13"><rect x=".5" y=".5" width="23" height="12" rx="3.5" fill="none" stroke="#E9EFF8" opacity=".4"/><rect x="2" y="2" width="17" height="9" rx="2" fill="#E9EFF8"/><path d="M25 4.5v4c.8-.3 1.3-1.1 1.3-2s-.5-1.7-1.3-2z" fill="#E9EFF8" opacity=".5"/></svg>'
    return f'<div class="sb"><span>7:04</span><i>{sig}{wifi}{bat}</i></div>'

def nav(on):
    items = [("home", "Home"), ("chart", "Markets"), ("swap", "Trade"), ("bot", "Bots"), ("user", "Account")]
    return '<div class="nav">' + "".join(f'<div class="{"on" if n==on else ""}">{ic(i,23)}<span>{n}</span></div>' for i, n in items) + '</div><div class="home"></div>'

def screen(inner, navon=None, cls=""):
    return f'<section class="screen {cls}">{statusbar()}{inner}{nav(navon) if navon else "<div class=home></div>"}</section>'

# ------------------------------------------------------------------ charts
def spark(vals, w=90, h=30, col=None, fill=True, sw=1.6):
    lo, hi = min(vals), max(vals); r = hi - lo or 1
    pts = [(i * w / (len(vals) - 1), h - 2 - (v - lo) / r * (h - 4)) for i, v in enumerate(vals)]
    col = col or (C["teal"] if vals[-1] >= vals[0] else C["red"])
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    gid = f"g{abs(hash((tuple(vals[:3]), w, h, col)))%99999}"
    f = (f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{col}" stop-opacity=".28"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></linearGradient></defs>'
         f'<path d="{d} L{w} {h} L0 {h}Z" fill="url(#{gid})"/>') if fill else ""
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="display:block">{f}<path d="{d}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round"/></svg>'

def candle_chart(cs, w=358, h=230, vol_h=44, last=None, grid=None, labels=True, ema=True, fs=10, window=None, times=None, cross=None, marks=None, hlines=None):
    pad_r = (fs * 5.6 if labels else 4)
    cw = (w - pad_r) / len(cs)
    lo = min(c["l"] for c in cs); hi = max(c["h"] for c in cs)
    if grid and not window: lo = min(lo, grid[0]); hi = max(hi, grid[1])
    rng = hi - lo; lo -= rng * .06; hi += rng * .06
    if window: lo, hi = window
    Y = lambda v: (hi - v) / (hi - lo) * (h - vol_h - 6)
    out = []
    # horizontal gridlines + price labels
    for k in range(5):
        v = lo + (hi - lo) * (k + .5) / 5; y = Y(v)
        out.append(f'<line x1="0" x2="{w-pad_r}" y1="{y:.1f}" y2="{y:.1f}" stroke="{C["line"]}" stroke-dasharray="2 4"/>')
        if labels: out.append(f'<text x="{w-pad_r+6}" y="{y+3.5:.1f}" fill="{C["dim"]}" font-family="PlexMono" font-size="{fs}">{v:,.0f}</text>')
    if grid:
        for k in range(grid[2] + 1):
            v = grid[0] + (grid[1] - grid[0]) * k / grid[2]
            if lo < v < hi:
                out.append(f'<line x1="0" x2="{w-pad_r}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{C["blue"]}" stroke-opacity=".22" stroke-width=".8"/>')
    vmax = max(c["v"] for c in cs)
    for i, c in enumerate(cs):
        x = i * cw + cw / 2; up = c["c"] >= c["o"]; col = C["teal"] if up else C["red"]
        out.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{Y(c["h"]):.1f}" y2="{Y(c["l"]):.1f}" stroke="{col}" stroke-width="{max(1, cw*.12):.1f}"/>')
        y1, y2 = Y(max(c["o"], c["c"])), Y(min(c["o"], c["c"]))
        out.append(f'<rect x="{x-cw*.34:.1f}" y="{y1:.1f}" width="{cw*.68:.1f}" height="{max(1,y2-y1):.1f}" fill="{col}" rx=".6"/>')
        vh = c["v"] / vmax * (vol_h - 6)
        out.append(f'<rect x="{x-cw*.34:.1f}" y="{h-vh:.1f}" width="{cw*.68:.1f}" height="{vh:.1f}" fill="{col}" opacity=".32"/>')
    if ema:
        for n, col in ((9, C["amber"]), (21, C["blue"])):
            k = 2 / (n + 1); e = cs[0]["c"]; pts = []
            for i, c in enumerate(cs):
                e = c["c"] * k + e * (1 - k); pts.append(f"{i*cw+cw/2:.1f} {Y(e):.1f}")
            out.append(f'<path d="M{" L".join(pts)}" fill="none" stroke="{col}" stroke-width="1.2" opacity=".85"/>')
    if last:
        y = Y(last)
        out.append(f'<line x1="0" x2="{w-pad_r}" y1="{y:.1f}" y2="{y:.1f}" stroke="{C["teal"]}" stroke-dasharray="3 3" stroke-width=".9"/>')
        if labels: out.append(f'<rect x="{w-pad_r+2}" y="{y-9:.1f}" width="{pad_r-2}" height="18" rx="3" fill="{C["teal"]}"/><text x="{w-pad_r+6}" y="{y+3.8:.1f}" fill="#06101f" font-family="PlexMono" font-weight="600" font-size="{fs}">{last:,.0f}</text>')
    if hlines:
        for v, col, txt in hlines:
            y = Y(v); out.append(f'<line x1="0" x2="{w-pad_r}" y1="{y:.1f}" y2="{y:.1f}" stroke="{col}" stroke-width="{fs/9:.1f}" stroke-dasharray="{fs*.6:.0f} {fs*.5:.0f}"/>')
            if txt: out.append(f'<text x="8" y="{y-fs*.45:.1f}" fill="{col}" font-family="PlexMono" font-size="{fs}">{txt}</text>')
    if marks:
        for i, v, col, kind in marks:
            x = i * cw + cw / 2; y = Y(v); r = fs * .55
            if kind == "buy": out.append(f'<path d="M{x-r} {y+r*2.2} L{x+r} {y+r*2.2} L{x} {y+r*.6}Z" fill="{col}"/>')
            elif kind == "sell": out.append(f'<path d="M{x-r} {y-r*2.2} L{x+r} {y-r*2.2} L{x} {y-r*.6}Z" fill="{col}"/>')
            else: out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="none" stroke="{col}" stroke-width="{fs/7:.1f}"/>')
    if times:
        for i, t in times:
            x = i * cw + cw / 2
            out.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="0" y2="{h-vol_h}" stroke="{C["line"]}" stroke-opacity=".6" stroke-dasharray="2 5"/>')
            anc = "start" if i == times[0][0] else "middle"
            out.append(f'<text x="{x if anc=="middle" else 4:.1f}" y="{h-vol_h+fs*1.3:.1f}" fill="{C["mute"]}" font-family="PlexMono" font-size="{fs}" text-anchor="{anc}">{t}</text>')
    if cross is not None:
        cc = cs[cross]; x = cross * cw + cw / 2; y = Y(cc["c"])
        out.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="0" y2="{h}" stroke="{C["ice"]}" stroke-opacity=".55" stroke-dasharray="4 4"/><line x1="0" x2="{w-pad_r}" y1="{y:.1f}" y2="{y:.1f}" stroke="{C["ice"]}" stroke-opacity=".55" stroke-dasharray="4 4"/>')
        bx = x + 20 if x < w * .55 else x - fs * 17 - 20
        out.append(f'<rect x="{bx:.1f}" y="{fs}" width="{fs*17:.0f}" height="{fs*6.4:.0f}" rx="{fs*.5:.0f}" fill="{C["s2"]}" stroke="{C["line"]}"/>')
        for k, (lab, v) in enumerate((("O", cc["o"]), ("H", cc["h"]), ("L", cc["l"]), ("C", cc["c"]))):
            out.append(f'<text x="{bx+fs*.8:.1f}" y="{fs*2.6+k*fs*1.35:.1f}" fill="{C["mute"]}" font-family="PlexMono" font-size="{fs}">{lab}</text><text x="{bx+fs*16.2:.1f}" y="{fs*2.6+k*fs*1.35:.1f}" fill="{C["ice"]}" font-family="PlexMono" font-size="{fs}" text-anchor="end">{v:,.2f}</text>')
        if labels: out.append(f'<rect x="{w-pad_r+2}" y="{y-fs*.9:.1f}" width="{pad_r-2}" height="{fs*1.8:.0f}" rx="3" fill="{C["ice"]}"/><text x="{w-pad_r+6}" y="{y+fs*.38:.1f}" fill="#06101f" font-family="PlexMono" font-size="{fs}">{cc["c"]:,.0f}</text>')
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="display:block">{"".join(out)}</svg>'

def line_chart(series, w=358, h=150, cols=None, fill_first=True, labels=None, dash=None, fs=10, zero=None):
    allv = [v for s in series for v in s]; lo, hi = min(allv), max(allv); r = hi - lo; lo -= r * .08; hi += r * .08
    cols = cols or [C["blue"], C["dim"]]
    out = []
    for k in range(4):
        y = h * (k + .5) / 4
        out.append(f'<line x1="0" x2="{w}" y1="{y:.1f}" y2="{y:.1f}" stroke="{C["line"]}" stroke-dasharray="2 4"/>')
    if zero is not None:
        y = (hi - zero) / (hi - lo) * h
        out.append(f'<line x1="0" x2="{w}" y1="{y:.1f}" y2="{y:.1f}" stroke="{C["mute"]}" stroke-opacity=".5" stroke-dasharray="5 4"/>')
    for si, s in enumerate(series):
        pts = [(i * w / (len(s) - 1), (hi - v) / (hi - lo) * h) for i, v in enumerate(s)]
        d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
        if si == 0 and fill_first:
            out.append(f'<defs><linearGradient id="lf{w}{h}" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="{cols[0]}" stop-opacity=".25"/><stop offset="1" stop-color="{cols[0]}" stop-opacity="0"/></linearGradient></defs><path d="{d} L{w} {h} L0 {h}Z" fill="url(#lf{w}{h})"/>')
        da = f' stroke-dasharray="{dash[si]}"' if dash and dash[si] else ""
        out.append(f'<path d="{d}" fill="none" stroke="{cols[si]}" stroke-width="{2 if si==0 else 1.5}"{da} stroke-linejoin="round"/>')
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="display:block;overflow:visible">{"".join(out)}</svg>'

def depth(w=358, h=90):
    a_cum, b_cum, out = 0, 0, []
    asks = [(p, q) for p, q in ASKS]; bids = [(p, q) for p, q in BIDS]
    tb = sum(q for _, q in bids); ta = sum(q for _, q in asks); m = max(tb, ta)
    bp = [(w/2, h)]; c = 0
    for i, (p, q) in enumerate(bids): c += q; bp += [(w/2 - (i+1)*w/2/len(bids), h - c/m*h*.92)]
    ap = [(w/2, h)]; c = 0
    for i, (p, q) in enumerate(asks): c += q; ap += [(w/2 + (i+1)*w/2/len(asks), h - c/m*h*.92)]
    f = lambda pts: "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="display:block">'
            f'<path d="{f(bp)} L0 {h}Z" fill="{C["teal"]}" fill-opacity=".16" stroke="{C["teal"]}" stroke-width="1.4"/>'
            f'<path d="{f(ap)} L{w} {h}Z" fill="{C["red"]}" fill-opacity=".14" stroke="{C["red"]}" stroke-width="1.4"/></svg>')

def donut(parts, s=120, w=16):
    tot = sum(v for v, _ in parts); a = -90; out = []; r = (s - w) / 2; cx = s / 2
    import math
    for v, col in parts:
        sweep = v / tot * 360; a2 = a + sweep - 1.2
        x1, y1 = cx + r * math.cos(math.radians(a)), cx + r * math.sin(math.radians(a))
        x2, y2 = cx + r * math.cos(math.radians(a2)), cx + r * math.sin(math.radians(a2))
        out.append(f'<path d="M{x1:.2f} {y1:.2f} A{r} {r} 0 {1 if sweep>180 else 0} 1 {x2:.2f} {y2:.2f}" stroke="{col}" stroke-width="{w}" fill="none"/>')
        a += sweep
    return f'<svg width="{s}" height="{s}" viewBox="0 0 {s} {s}">{"".join(out)}</svg>'
