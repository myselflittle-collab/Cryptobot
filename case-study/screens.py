"""The 20 CryptoBot app screens (390 x 844). Each function returns one <section class=screen>."""
from ui import *

P = PRICES
BOT_PNL = GRID["total"] + DCA["unreal"] + DCA["closed_profit"]          # live bots only
BOT_VAL = GRID["invest"] + DCA["invest"] + BOT_PNL
FREE = EQUITY - BOT_VAL

def hdr(title, sub=None, left=None, right=None):
    l = f'<div class="ib">{ic(left,20)}</div>' if left else ""
    r = right or ""
    s = f'<div class="sub">{sub}</div>' if sub else ""
    return f'<div class="top"><div style="display:flex;gap:12px;align-items:center">{l}<div><h1>{title}</h1>{s}</div></div><div style="display:flex;gap:8px">{r}</div></div>'

def pxrow(sym, qty=None, sp=True):
    d = P[sym]; v = f'{d["px"]:,.4f}' if d["px"] < 10 else f'{d["px"]:,.2f}'
    right = (f'<div style="text-align:right"><div class="m" style="font-size:14px">{usd(value(sym,qty))}</div><div class="m mu" style="font-size:11.5px">{qty:g} {sym}</div></div>' if qty is not None
             else f'<div style="text-align:right"><div class="m" style="font-size:14px">{v}</div><div class="m {"up" if d["d24"]>=0 else "dn"}" style="font-size:11.5px">{pct(d["d24"])}</div></div>')
    import random
    rnd = random.Random(sym); s = [d["px"] * (1 - d["d24"]/100) * (1 + rnd.gauss(0, .006)) for _ in range(22)]
    s = [d["px"] * (1 - d["d24"]/100) + (d["px"] * d["d24"]/100) * (i/23) + d["px"]*rnd.gauss(0,.004) for i in range(23)] + [d["px"]]
    mid = spark(s, 64, 24) if sp else ""
    return f'<div class="li">{coin(sym,34)}<div style="flex:1"><div style="font:600 14px Plex">{sym}<span class="mu" style="font-weight:400"> /USDT</span></div><div class="mu" style="font-size:11.5px">{d["name"]}</div></div>{mid}{right}</div>'

# 01 welcome / mode
def s01():
    return screen(f'''
<div style="padding:30px 24px 0;flex:1;display:flex;flex-direction:column">
  <div style="display:flex;align-items:center;gap:10px">{LOGO(34)}<span style="font:600 19px Plex">CryptoBot</span></div>
  <h1 style="font:600 34px/1.12 Plex;letter-spacing:-.02em;margin-top:44px">Automate execution.<br><span class="bl">Keep control.</span></h1>
  <p class="mu" style="font-size:14.5px;line-height:1.5;margin-top:14px">Rule-based bots for spot markets. Every order explained, every risk limit set by you, and a stop button that is always one tap away.</p>
  <div style="margin:26px 0 0" class="card">
    <div class="lab" style="margin-bottom:10px">How do you want to start?</div>
    <div class="li" style="border:1px solid {C['blue']};border-radius:12px;padding:12px;background:rgba(91,157,255,.07)">{ic('flask',22,C['amber'])}<div style="flex:1"><div style="font:600 14px Plex">Paper trading <span class="mode paper" style="margin-left:6px">PAPER</span></div><div class="mu" style="font-size:12px;margin-top:2px">$10,000 virtual balance, live prices. No exchange needed.</div></div>{ic('check',20,C['blue'])}</div>
    <div class="li" style="border:1px solid {C['line']};border-radius:12px;padding:12px;margin-top:8px">{ic('key',22,C['teal'])}<div style="flex:1"><div style="font:600 14px Plex">Connect an exchange <span class="mode live" style="margin-left:6px">LIVE</span></div><div class="mu" style="font-size:12px;margin-top:2px">Trade-only API key. Withdrawals are never requested.</div></div></div>
  </div>
  <div style="flex:1"></div>
  <div class="btn" style="margin-bottom:12px">Start with paper trading</div>
  <p class="dim" style="font-size:11px;text-align:center;line-height:1.45;margin-bottom:34px">Crypto is volatile. Bots can and do lose money. Concept app with simulated data.</p>
</div>''')

def LOGO(s=34, bg=None):
    bg = bg or C["blue"]
    return (f'<svg width="{s}" height="{s}" viewBox="0 0 40 40"><rect width="40" height="40" rx="10" fill="{bg}"/>'
            f'<path d="M27 13.5H17.5a6.5 6.5 0 000 13H27" fill="none" stroke="#06101f" stroke-width="4" stroke-linecap="round"/>'
            f'<rect x="25.5" y="18" width="4" height="4" rx="1" fill="#06101f"/></svg>')

# 02 exchange connection
def s02():
    perms = [("Read balances & orders", True, "Required"), ("Spot trading", True, "Required"), ("Futures & margin", False, "Not used"), ("Withdrawals", False, "Never requested")]
    pr = "".join(f'<div class="row" style="padding:10px 0;border-bottom:1px solid {C["line"]}"><div style="display:flex;gap:10px;align-items:center">{ic("check" if on else "x",18,C["teal"] if on else C["red"])}<span style="font-size:13.5px">{t}</span></div><span class="chip {"t" if on else "r"}">{n}</span></div>' for t, on, n in perms)
    return screen(f'''{hdr("Connect exchange", "Step 2 of 3", "back")}
<div class="body">
  <div class="seg"><span class="on">Binance</span><span>Coinbase</span><span>Kraken</span><span>OKX</span></div>
  <div class="field"><div class="lab">API key</div><div class="v"><span>kX9e…b41Q</span>{ic('check',18,C['teal'])}</div></div>
  <div class="field f"><div class="lab">Secret key</div><div class="v"><span>••••••••••••••••••••</span>{ic('eye',18,C['mute'])}</div></div>
  <div class="card" style="padding:4px 14px"><div class="lab" style="padding-top:10px">Permissions we found on this key</div>{pr}</div>
  <div class="note">{ic('shield',22,C['blue'])}<span>Keys are encrypted on your device and stored in the secure enclave. If a key allows withdrawals, CryptoBot refuses it and tells you how to fix it.</span></div>
  <div class="note e">{ic('lock',22,C['red'])}<span><b style="color:{C['ice']}">IP whitelist off.</b> Add 18.142.6.0/24 on your exchange so this key only works from CryptoBot servers.</span></div>
  <div style="flex:1"></div>
  <div class="btn" style="margin-bottom:34px">Verify and connect</div>
</div>''')

# 03 portfolio dashboard
def s03():
    parts = [(value("USDT", 7912.40), C["teal"]), (value("BTC", .145), "#F7931A"), (value("ETH", 1.8), "#627EEA"), (value("SOL", 16), "#9B6BFF")]
    leg = "".join(f'<div class="row" style="font-size:12px;padding:3px 0"><span style="display:flex;gap:7px;align-items:center"><i style="width:8px;height:8px;border-radius:2px;background:{c}"></i>{n}</span><span class="m">{v/EQUITY*100:.1f}%</span></div>' for (v, c), n in zip(parts, ["USDT", "BTC", "ETH", "SOL"]))
    return screen(f'''{hdr("Portfolio", "Binance · spot", None, f'<span class="mode live" style="align-self:center">LIVE</span><div class="ib">{ic("bell",20)}<i class="dot"></i></div>')}
<div class="body">
  <div class="card" style="padding:16px">
    <div class="lab">Total equity</div>
    <div class="row" style="align-items:flex-end;margin-top:6px"><div class="m" style="font:600 32px PlexMono;letter-spacing:-.03em">{usd(EQUITY)}</div></div>
    <div style="display:flex;gap:8px;margin-top:6px;font-size:12.5px"><span class="m dn">{usd(PNL30,2,True)} ({pct(PNL30_PCT)})</span><span class="mu">30 days</span></div>
    <div style="margin:14px -4px 4px">{line_chart([EQ_30D, [EQ_30D[0]*v/BTC_30D[0] for v in BTC_30D]], 334, 92, [C['blue'], C['dim']], dash=[None,'3 4'])}</div>
    <div class="row" style="font-size:11px"><span class="mu">24 Nov</span><span style="display:flex;gap:12px"><span><i style="display:inline-block;width:10px;height:2px;background:{C['blue']};vertical-align:middle"></i> You</span><span class="mu"><i style="display:inline-block;width:10px;border-top:2px dashed {C['dim']};vertical-align:middle"></i> Holding BTC {pct(P['BTC']['d30'])}</span></span><span class="mu">23 Dec</span></div>
  </div>
  <div class="row" style="gap:10px">
    <div class="card" style="flex:1;padding:12px"><div class="lab">In bots</div><div class="m" style="font-size:17px;margin-top:4px">{usd(BOT_VAL)}</div><div class="m dn" style="font-size:11.5px">{usd(BOT_PNL,2,True)}</div></div>
    <div class="card" style="flex:1;padding:12px"><div class="lab">Free balance</div><div class="m" style="font-size:17px;margin-top:4px">{usd(FREE)}</div><div class="mu" style="font-size:11.5px">Not at risk from bots</div></div>
  </div>
  <div class="card" style="display:flex;gap:16px;align-items:center;padding:12px 14px">{donut(parts, 96, 13)}<div style="flex:1">{leg}</div></div>
  <div class="card" style="padding:4px 14px">
    <div class="li">{ic('grid',19,C['blue'])}<div style="flex:1;font-size:13px">Grid · BTC</div><span class="m dn" style="font-size:12.5px">{usd(GRID['total'],2,True)}</span><span class="mu" style="font-size:11px;width:56px;text-align:right">Running</span></div>
    <div class="li">{ic('dca',19,C['teal'])}<div style="flex:1;font-size:13px">DCA · ETH</div><span class="m up" style="font-size:12.5px">{usd(DCA['closed_profit']+DCA['unreal'],2,True)}</span><span class="mu" style="font-size:11px;width:56px;text-align:right">Running</span></div>
    <div class="li">{ic('signal',19,C['amber'])}<div style="flex:1;font-size:13px">Signal · SOL <span class="mode paper" style="margin-left:4px">PAPER</span></div><span class="m dn" style="font-size:12.5px">{usd(SIG['profit'],2,True)}</span><span class="mu" style="font-size:11px;width:56px;text-align:right">Waiting</span></div>
  </div>
</div>''', "Home")

# 04 markets watchlist
def s04():
    rows = "".join(pxrow(s) for s in ["BTC", "ETH", "SOL", "XRP"])
    return screen(f'''{hdr("Markets", f"Spot · prices {SNAP}", None, f'<div class="ib">{ic("search",20)}</div>')}
<div class="body">
  <div class="note w" style="padding:9px 12px">{ic('chart',20,C['amber'])}<span><b style="color:{C['ice']}">Bear market.</b> BTC {pct(P['BTC']['d30'])} in 30 days, {pct(P['BTC']['d24'])} in the last 24 h.</span></div>
  <div class="tabs"><span class="on">Watchlist</span><span>Top volume</span><span>Gainers</span><span>Losers</span></div>
  <div>{rows}</div>
  <div class="card" style="padding:12px 14px"><div class="row"><span class="lab">Fear &amp; greed</span><span class="chip r">Fear · 27</span></div>
    <div class="bar" style="margin-top:10px;height:8px;background:linear-gradient(90deg,{C['red']},{C['amber']},{C['teal']})"></div>
    <div style="position:relative;height:10px"><i style="position:absolute;left:27%;top:-3px;width:3px;height:14px;background:{C['ice']};border-radius:2px"></i></div>
  </div>
  <div class="card" style="padding:4px 14px"><div class="lab" style="padding-top:10px">Your price alerts</div>
    <div class="li">{ic('bell',18,C['blue'])}<span style="flex:1;font-size:13px">BTC above 48,000</span><span class="m mu" style="font-size:12px">+1.72% away</span></div>
    <div class="li">{ic('bell',18,C['blue'])}<span style="flex:1;font-size:13px">ETH below 1,450</span><span class="m mu" style="font-size:12px">−4.48% away</span></div>
  </div>
</div>''', "Markets")

# 05 pair detail
def s05():
    tf = "".join(f'<span class="chip {"on" if t=="1H" else ""}">{t}</span>' for t in ["15m", "1H", "4H", "1D", "1W"])
    return screen(f'''{hdr("BTC/USDT", "Bitcoin · Binance spot", "back", f'<div class="ib">{ic("star",19,C["amber"])}</div>')}
<div class="body" style="gap:10px">
  <div><div class="m" style="font:600 30px PlexMono;letter-spacing:-.03em">47,189.33</div>
  <div style="display:flex;gap:10px;font-size:12.5px;margin-top:2px"><span class="m up">+1,841.44 ({pct(P['BTC']['d24'])})</span><span class="mu">24 h</span></div></div>
  <div class="row" style="font-size:11px"><span class="mu">24h high <b class="m" style="color:{C['ice']};font-weight:500">47,612.40</b></span><span class="mu">low <b class="m" style="color:{C['ice']};font-weight:500">45,210.15</b></span><span class="mu">vol <b class="m" style="color:{C['ice']};font-weight:500">$31.8B</b></span></div>
  <div style="display:flex;gap:6px">{tf}<span style="flex:1"></span><span class="chip">{ic('filter',14)} EMA</span></div>
  <div style="margin:2px -4px 0">{candle_chart(BTC_1H, 362, 262, 46, last=47189.33)}</div>
  <div class="row" style="font-size:10.5px"><span style="color:{C['amber']}">EMA 9 · 47,012</span><span class="bl">EMA 21 · 46,640</span><span class="mu">Candles simulated</span></div>
  <div class="row" style="gap:10px;margin-top:4px"><div class="btn" style="flex:1;background:{C['teal']}">Buy</div><div class="btn r" style="flex:1">Sell</div><div class="btn g" style="flex:1.3">{ic('bot',18)} Run a bot</div></div>
</div>''', "Markets")

# 06 order book + trades
def s06():
    mx = max(q for _, q in ASKS + BIDS)
    a = "".join(f'<div class="row m" style="font-size:12px;padding:3px 0;position:relative"><i style="position:absolute;right:0;top:1px;bottom:1px;width:{q/mx*100:.0f}%;background:rgba(255,107,120,.1)"></i><span class="dn" style="position:relative">{p:,.2f}</span><span style="position:relative">{q:.4f}</span></div>' for p, q in reversed(ASKS[:7]))
    b = "".join(f'<div class="row m" style="font-size:12px;padding:3px 0;position:relative"><i style="position:absolute;right:0;top:1px;bottom:1px;width:{q/mx*100:.0f}%;background:rgba(53,212,176,.1)"></i><span class="up" style="position:relative">{p:,.2f}</span><span style="position:relative">{q:.4f}</span></div>' for p, q in BIDS[:7])
    t = "".join(f'<div class="row m" style="font-size:11.5px;padding:3px 0"><span class="{"up" if s=="buy" else "dn"}">{p}</span><span>{q}</span><span class="mu">{tm}</span></div>' for p, q, s, tm in TRADES)
    return screen(f'''{hdr("Order book", "BTC/USDT · depth 0.01", "back")}
<div class="body" style="gap:10px">
  <div class="card" style="padding:8px 12px">{depth(334, 70)}</div>
  <div class="card" style="padding:10px 14px">
    <div class="row lab" style="margin-bottom:4px"><span>Price (USDT)</span><span>Size (BTC)</span></div>
    {a}
    <div class="row" style="padding:7px 0;border-top:1px solid {C['line']};border-bottom:1px solid {C['line']};margin:4px 0"><span class="m up" style="font:600 16px PlexMono">47,189.33</span><span class="mu" style="font-size:11px">Spread 0.01 · 0.00002%</span></div>
    {b}
  </div>
  <div class="card" style="padding:10px 14px"><div class="row lab" style="margin-bottom:4px"><span>Recent trades</span><span>Size</span><span>Time ET</span></div>{t}</div>
</div>''', "Markets")

# 07 positions & P&L
def s07():
    pos = [("BTC", .145, 52410.00), ("ETH", 1.80, 1689.40), ("SOL", 16.0, 61.85)]
    rows = ""
    for s, q, avg in pos:
        u = (P[s]["px"] - avg) * q; up = u / (avg * q) * 100
        rows += f'''<div class="card" style="padding:12px 14px"><div class="row">{coin(s,30)}<div style="flex:1"><div style="font:600 14px Plex">{s} <span class="chip" style="margin-left:4px">Spot</span></div><div class="mu m" style="font-size:11.5px">{q:g} {s} · avg {avg:,.2f}</div></div><div style="text-align:right"><div class="m {"up" if u>=0 else "dn"}" style="font-size:14px">{usd(u,2,True)}</div><div class="m {"up" if u>=0 else "dn"}" style="font-size:11.5px">{pct(up)}</div></div></div>
        <div class="row m" style="font-size:11px;margin-top:9px;color:{C['mute']}"><span>Mark {P[s]["px"]:,.2f}</span><span>Value {usd(value(s,q))}</span><span>Fees {usd(q*avg*.001)}</span></div></div>'''
    unreal = sum((P[s]["px"] - a) * q for s, q, a in pos)
    return screen(f'''{hdr("Positions", "Live · spot only, no leverage")}
<div class="body">
  <div class="tabs"><span class="on">Positions 3</span><span>Open orders 41</span><span>History</span></div>
  <div class="row" style="gap:10px">
    <div class="card" style="flex:1;padding:12px"><div class="lab">Unrealised</div><div class="m dn" style="font-size:17px;margin-top:4px">{usd(unreal,2,True)}</div></div>
    <div class="card" style="flex:1;padding:12px"><div class="lab">Realised · 30d</div><div class="m up" style="font-size:17px;margin-top:4px">+$127.68</div></div>
  </div>
  {rows}
  <div class="card" style="padding:12px 14px"><div class="row"><span class="lab">Exposure</span><span class="m" style="font-size:12px">57% in crypto · 43% USDT</span></div><div class="bar" style="margin-top:9px;height:8px"><i style="width:37.1%;background:#F7931A"></i><i style="width:14.8%;background:#627EEA"></i><i style="width:5.1%;background:#9B6BFF"></i><i style="flex:1;background:{C['teal']}55"></i></div></div>
  <div class="note">{ic('info',20,C['blue'])}<span>Unrealised P&amp;L uses the last trade price. Fees are shown at your exchange's 0.10% spot rate.</span></div>
</div>''', "Trade")

# 08 orders & history
def s08():
    h = [("Grid bot", "BUY", "BTC", "0.0027", "47,000.00", "07:02", "Filled"), ("Grid bot", "SELL", "BTC", "0.0027", "47,200.00", "06:41", "Filled"),
         ("DCA bot", "BUY", "ETH", "0.1287", "1,523.28", "05:12", "Filled"), ("Manual", "BUY", "SOL", "4.00", "56.90", "Yesterday", "Filled"),
         ("Grid bot", "BUY", "BTC", "0.0028", "45,400.00", "Yesterday", "Filled"), ("Signal bot", "BUY", "SOL", "5.20", "57.35", "Yesterday", "Paper"),
         ("Grid bot", "SELL", "BTC", "0.0027", "48,200.00", "21 Dec", "Cancelled")]
    rows = "".join(f'''<div class="li"><div class="ib" style="width:34px;height:34px;background:{C['s2']}">{ic('bot' if 'bot' in by else 'user',17,C['mute'])}</div><div style="flex:1"><div style="font:500 13.5px Plex"><span class="{"up" if sd=="BUY" else "dn"}">{sd}</span> {q} {s}</div><div class="mu" style="font-size:11.5px">{by} · {tm}</div></div><div style="text-align:right"><div class="m" style="font-size:13px">{px}</div><span class="chip {"t" if st=="Filled" else "a" if st=="Paper" else ""}" style="font-size:10px;padding:2px 7px;margin-top:3px">{st}</span></div></div>''' for by, sd, s, q, px, tm, st in h)
    return screen(f'''{hdr("Orders", None, None, f'<div class="ib">{ic("filter",19)}</div>')}
<div class="body">
  <div class="tabs"><span>Positions 3</span><span>Open orders 41</span><span class="on">History</span></div>
  <div style="display:flex;gap:6px"><span class="chip on">All</span><span class="chip">Bots</span><span class="chip">Manual</span><span class="chip">Filled</span><span class="chip">Cancelled</span></div>
  <div>{rows}</div>
  <div class="row mu" style="font-size:11.5px"><span>Fees paid · 30 days</span><span class="m" style="color:{C['ice']}">$21.84</span></div>
</div>''', "Trade")

# 09 my bots
def s09():
    def bc(icn, name, pair, mode, inv, pnl, sub, col, status):
        return f'''<div class="card"><div class="row"><div style="display:flex;gap:11px;align-items:center"><div class="ib" style="background:{col}22">{ic(icn,20,col)}</div><div><div style="font:600 14.5px Plex">{name}</div><div class="mu" style="font-size:12px">{pair}</div></div></div><span class="mode {mode.lower()}">{mode.upper()}</span></div>
        <div class="row" style="margin-top:12px"><div><div class="lab">Invested</div><div class="m" style="font-size:14px;margin-top:2px">{usd(inv)}</div></div><div><div class="lab">Total P&amp;L</div><div class="m {"up" if pnl>=0 else "dn"}" style="font-size:14px;margin-top:2px">{usd(pnl,2,True)}</div></div><div style="text-align:right"><div class="lab">Status</div><div style="font-size:12.5px;margin-top:2px;display:flex;gap:5px;align-items:center;justify-content:flex-end"><i style="width:7px;height:7px;border-radius:50%;background:{C['teal'] if status=='Running' else C['amber']}"></i>{status}</div></div></div>
        <div class="mu" style="font-size:11.5px;margin-top:10px;padding-top:9px;border-top:1px solid {C['line']}">{sub}</div></div>'''
    return screen(f'''{hdr("My bots", "3 bots · 2 live, 1 paper", None, f'<div class="ib" style="background:{C["blue"]}">{ic("plus",20,"#06101f")}</div>')}
<div class="body">
  <div class="card" style="padding:12px 14px;display:flex;justify-content:space-between"><div><div class="lab">Live bots P&amp;L</div><div class="m dn" style="font-size:20px;margin-top:3px">{usd(BOT_PNL,2,True)}</div></div><div style="text-align:right"><div class="lab">Realised · 30d</div><div class="m up" style="font-size:20px;margin-top:3px">+$127.68</div></div></div>
  {bc('grid','Grid · range trader','BTC/USDT · 43,000–51,000',"Live",GRID['invest'],GRID['total'],f"58 trades · grid profit {usd(GRID['grid_profit'],2,True)} · unrealised {usd(GRID['unreal'],2,True)}",C['blue'],'Running')}
  {bc('dca','DCA · accumulate','ETH/USDT · 3 of 5 safety orders',"Live",DCA['invest'],DCA['closed_profit']+DCA['unreal'],f"4 cycles closed {usd(DCA['closed_profit'],2,True)} · avg entry 1,553.30",C['teal'],'Running')}
  {bc('signal','Signal · RSI + EMA','SOL/USDT · 4 of 7 signals taken',"Paper",SIG['invest'],SIG['profit'],"Paper result before going live · waiting for RSI < 30",C['amber'],'Waiting')}
</div>''', "Bots")

# 10 strategy selection
def s10():
    def st(icn, n, d, good, bad, col, on=False):
        return f'''<div class="card" style="{"border-color:"+C['blue']+";background:rgba(91,157,255,.06)" if on else ""}"><div class="row"><div style="display:flex;gap:11px;align-items:center"><div class="ib" style="background:{col}22">{ic(icn,21,col)}</div><div style="font:600 15px Plex">{n}</div></div>{ic('check',20,C['blue']) if on else ''}</div>
        <p class="mu" style="font-size:12.5px;line-height:1.45;margin-top:8px">{d}</p>
        <div style="display:flex;flex-direction:column;gap:5px;margin-top:10px;font-size:12px"><span class="up" style="display:flex;gap:6px">{ic('check',15,C['teal'])}{good}</span><span class="dn" style="display:flex;gap:6px">{ic('alert',15,C['red'])}{bad}</span></div></div>'''
    return screen(f'''{hdr("New bot", "Choose a strategy", "x")}
<div class="body">
  {st('grid','Grid','Places buy and sell orders on fixed levels inside a price range and earns from each bounce.','Works in sideways, choppy markets','Loses value if price leaves the range downward',C['blue'],True)}
  {st('dca','DCA','Buys in steps as price falls, then sells the whole position at a take-profit.','Lowers your average entry in a decline','Can hold a loss for a long time in a deep fall',C['teal'])}
  {st('signal','Signal','Enters only when your indicator rules fire, with a stop and target on every trade.','You decide exactly when it trades','False signals in fast markets; slippage on stops',C['amber'])}
  <div class="btn" style="margin-top:auto;margin-bottom:34px">Configure grid bot</div>
</div>''')

# 11 grid config
def s11():
    rng = candle_chart(BTC_4H, 358, 170, 0, last=47189.33, grid=(43000, 51000, 20), labels=False, ema=False)
    return screen(f'''{hdr("Grid bot", "BTC/USDT · step 1 of 3", "back")}
<div class="body" style="gap:10px">
  <div class="card" style="padding:10px 0 6px;position:relative">{rng}<div class="row m" style="font-size:10.5px;padding:4px 12px 0"><span class="dn">Lower 43,000</span><span class="mu">4H · 10 days</span><span class="up">Upper 51,000</span></div></div>
  <div class="row" style="gap:10px"><div class="field" style="flex:1"><div class="lab">Lower price</div><div class="v">43,000</div></div><div class="field" style="flex:1"><div class="lab">Upper price</div><div class="v">51,000</div></div></div>
  <div class="row" style="gap:10px"><div class="field f" style="flex:1"><div class="lab">Grids</div><div class="v">40 <span class="mu" style="font-size:12px">arithmetic</span></div></div><div class="field" style="flex:1"><div class="lab">Investment</div><div class="v">5,000 <span class="mu" style="font-size:12px">USDT</span></div></div></div>
  <div class="card" style="padding:6px 14px">
    <div class="kv"><span class="mu">Profit per grid, after 0.20% fees</span><b>0.19–0.27%</b></div>
    <div class="kv"><span class="mu">Order size</span><b>0.0025–0.0029 BTC</b></div>
    <div class="kv"><span class="mu">Loss if BTC hits 43,000</span><b class="dn">−$458.60</b></div>
    <div class="kv"><span class="mu">Range vs 30-day volatility</span><b>±8.5% · covers 81%</b></div>
  </div>
  <div class="note w">{ic('alert',20,C['amber'])}<span>Below 43,000 the bot stops buying and holds BTC. It does not sell at a loss unless you add a stop.</span></div>
  <div class="btn" style="margin-top:auto;margin-bottom:34px">Next: risk limits</div>
</div>''')

# 12 DCA config
def s12():
    steps = [("Base", 1602.40, 100), ("SO 1", 1562.34, 140), ("SO 2", 1523.28, 196), ("SO 3", 1485.20, 274), ("SO 4", 1448.07, 384), ("SO 5", 1411.87, 538)]
    mx = 538
    bars = "".join(f'<div style="display:flex;align-items:center;gap:8px;font-size:11.5px"><span class="mu" style="width:34px">{n}</span><div style="flex:1;height:16px;background:{C["s2"]};border-radius:4px;overflow:hidden"><i style="display:block;height:100%;width:{a/mx*100:.0f}%;background:{C["teal"] if i<3 else C["teal"]+"55"}"></i></div><span class="m" style="width:62px;text-align:right">{p:,.2f}</span><span class="m mu" style="width:42px;text-align:right">${a}</span></div>' for i, (n, p, a) in enumerate(steps))
    return screen(f'''{hdr("DCA bot", "ETH/USDT · step 1 of 3", "back")}
<div class="body" style="gap:10px">
  <div class="row" style="gap:10px"><div class="field" style="flex:1"><div class="lab">Base order</div><div class="v">100 <span class="mu" style="font-size:12px">USDT</span></div></div><div class="field" style="flex:1"><div class="lab">Safety orders</div><div class="v">5</div></div></div>
  <div class="row" style="gap:10px"><div class="field f" style="flex:1"><div class="lab">Price step</div><div class="v">2.5%</div></div><div class="field" style="flex:1"><div class="lab">Size multiplier</div><div class="v">1.4×</div></div></div>
  <div class="field"><div class="lab">Take profit from average</div><div class="v">1.8% <span class="mu" style="font-size:12px">sells the whole position</span></div></div>
  <div class="card" style="display:flex;flex-direction:column;gap:7px"><div class="row" style="margin-bottom:2px"><span class="lab">Order ladder</span><span class="mu" style="font-size:11px">3 of 5 filled</span></div>{bars}</div>
  <div class="card" style="padding:6px 14px">
    <div class="kv"><span class="mu">Max capital used</span><b>$1,632.00</b></div>
    <div class="kv"><span class="mu">Covers a drop to</span><b>1,411.87 (−11.9%)</b></div>
  </div>
  <div class="btn" style="margin-top:auto;margin-bottom:34px">Next: risk limits</div>
</div>''')

# 13 signal config
def s13():
    return screen(f'''{hdr("Signal bot", "SOL/USDT · step 1 of 3", "back")}
<div class="body" style="gap:10px">
  <div class="lab">Enter when all are true</div>
  <div class="card" style="padding:4px 14px">
    <div class="li">{ic('signal',20,C['amber'])}<div style="flex:1;font-size:13.5px">RSI (14) on 1H <b class="m">&lt; 30</b></div><span class="chip">Edit</span></div>
    <div class="li">{ic('chart',20,C['blue'])}<div style="flex:1;font-size:13.5px">EMA 9 crosses above EMA 21</div><span class="chip">Edit</span></div>
    <div class="li">{ic('clock',20,C['mute'])}<div style="flex:1;font-size:13.5px">24 h volume <b class="m">&gt; $1.5B</b></div><span class="chip">Edit</span></div>
  </div>
  <div class="row mu" style="font-size:12.5px"><span>{ic('plus',15)} Add condition</span><span>AND</span></div>
  <div class="lab" style="margin-top:4px">On every trade</div>
  <div class="row" style="gap:10px"><div class="field" style="flex:1"><div class="lab">Stop loss</div><div class="v dn">−4.0%</div></div><div class="field" style="flex:1"><div class="lab">Take profit</div><div class="v up">+6.0%</div></div></div>
  <div class="row" style="gap:10px"><div class="field" style="flex:1"><div class="lab">Size per trade</div><div class="v">250 <span class="mu" style="font-size:12px">USDT</span></div></div><div class="field" style="flex:1"><div class="lab">Max open</div><div class="v">2</div></div></div>
  <div class="note w">{ic('alert',20,C['amber'])}<span>A stop-loss is a market order once triggered. In a fast move it can fill below −4%.</span></div>
  <div class="card" style="padding:10px 14px"><div class="row"><span style="font-size:13px">Last 30 days, these rules fired</span><b class="m">7 times</b></div></div>
  <div class="btn" style="margin-top:auto;margin-bottom:34px">Next: risk limits</div>
</div>''')

# 14 risk settings
def s14():
    def r(t, v, s, on=True): return f'<div class="row" style="padding:11px 0;border-bottom:1px solid {C["line"]}"><div><div style="font-size:13.5px">{t}</div><div class="mu" style="font-size:11.5px;margin-top:2px">{s}</div></div><div style="display:flex;gap:10px;align-items:center"><b class="m" style="font-size:13.5px;font-weight:500">{v}</b><span class="toggle {"on" if on else ""}"></span></div></div>'
    return screen(f'''{hdr("Risk limits", "Grid bot · step 2 of 3", "back")}
<div class="body" style="gap:10px">
  <div class="card"><div class="row"><span class="lab">Capital at risk</span><span class="m" style="font-size:12px">5,000 of {FREE:,.0f} free</span></div>
    <div class="bar" style="margin-top:10px;height:8px"><i style="width:{5000/FREE*100:.0f}%;background:{C['blue']}"></i></div>
    <div class="row mu" style="font-size:11px;margin-top:6px"><span>This bot {5000/FREE*100:.0f}%</span><span>Max per bot you set: 60%</span></div></div>
  <div class="card" style="padding:0 14px">
    {r("Stop the bot at loss","−$600 · −12%","Cancels orders, keeps your coins")}
    {r("Sell everything on stop","Off","Market-sells BTC when the stop fires",False)}
    {r("Take profit and stop","+$450 · +9%","Closes the grid when reached")}
    {r("Pause if price leaves range","On","Restart manually or automatically")}
    {r("Daily loss limit · all bots","−$250","Pauses every bot until tomorrow")}
  </div>
  <div class="note">{ic('shield',20,C['blue'])}<span>Limits run on our servers, so they still work when your phone is off. A kill switch stays pinned on every bot screen.</span></div>
  <div class="btn" style="margin-top:auto;margin-bottom:34px">Next: review</div>
</div>''')

# 15 backtest setup
def s15():
    return screen(f'''{hdr("Backtest", "Grid · BTC/USDT", "back")}
<div class="body" style="gap:10px">
  <div class="field"><div class="lab">Period</div><div class="v">1 Oct – 22 Dec 2026 <span class="mu" style="font-size:12px">83 days</span></div></div>
  <div class="seg"><span>30 d</span><span class="on">3 mo</span><span>6 mo</span><span>1 yr</span><span>Custom</span></div>
  <div class="row" style="gap:10px"><div class="field" style="flex:1"><div class="lab">Start capital</div><div class="v">1,000 <span class="mu" style="font-size:12px">USDT</span></div></div><div class="field" style="flex:1"><div class="lab">Candles</div><div class="v">1 m</div></div></div>
  <div class="card" style="padding:6px 14px"><div class="lab" style="padding:8px 0 2px">Assumptions · always on</div>
    <div class="kv"><span class="mu">Exchange fee</span><b>0.10% per fill</b></div>
    <div class="kv"><span class="mu">Slippage</span><b>0.05% per fill</b></div>
    <div class="kv"><span class="mu">Order fill rule</span><b>price must trade through</b></div>
    <div class="kv"><span class="mu">Benchmark</span><b>buy and hold BTC</b></div>
  </div>
  <div class="note w">{ic('info',20,C['amber'])}<span>Backtests use history. A grid tuned to the past range often fails in the next one. Results are not a forecast.</span></div>
  <div class="btn" style="margin-top:auto;margin-bottom:34px">{ic('play',18,'#06101f')} Run backtest</div>
</div>''')

# 16 backtest results
def s16():
    return screen(f'''{hdr("Backtest results", BT['period'], "back")}
<div class="body" style="gap:10px">
  <div class="card"><div class="row"><div><div class="lab">Final balance</div><div class="m" style="font:600 26px PlexMono;margin-top:3px">$968.00</div><div class="m dn" style="font-size:12.5px">−$32.00 · −3.20%</div></div><div style="text-align:right"><div class="lab">Holding BTC</div><div class="m" style="font-size:18px;margin-top:3px">$770.50</div><div class="m dn" style="font-size:12.5px">−22.95%</div></div></div>
    <div style="margin:12px -4px 4px">{line_chart([BT_BOT, BT_HODL], 334, 110, [C['blue'], C['dim']], dash=[None,'3 4'], zero=1000)}</div>
    <div class="row mu" style="font-size:11px"><span>1 Oct</span><span>— Grid bot · - - Hold BTC</span><span>22 Dec</span></div></div>
  <div class="row" style="gap:8px;text-align:center">
    <div class="card" style="flex:1;padding:10px 6px"><div class="lab">Max drawdown</div><div class="m dn" style="font-size:15px;margin-top:3px">−11.40%</div></div>
    <div class="card" style="flex:1;padding:10px 6px"><div class="lab">Trades</div><div class="m" style="font-size:15px;margin-top:3px">212</div></div>
    <div class="card" style="flex:1;padding:10px 6px"><div class="lab">Fees + slip</div><div class="m" style="font-size:15px;margin-top:3px">$8.00</div></div>
  </div>
  <div class="note">{ic('info',20,C['blue'])}<span>The bot lost money, but lost 19.75 points less than holding. Most loss came from BTC held below the range in late November.</span></div>
  <div class="btn" style="margin-top:auto">Use these settings</div>
  <div class="btn o" style="margin-bottom:34px">Try paper trading first</div>
</div>''')

# 17 launch review
def s17():
    return screen(f'''{hdr("Review and launch", "Grid bot · step 3 of 3", "back")}
<div class="body" style="gap:10px">
  <div class="card" style="padding:6px 14px">
    <div class="kv"><span class="mu">Pair</span><b>BTC/USDT · Binance spot</b></div>
    <div class="kv"><span class="mu">Range</span><b>43,000 – 51,000</b></div>
    <div class="kv"><span class="mu">Grids</span><b>40 · arithmetic</b></div>
    <div class="kv"><span class="mu">Investment</span><b>5,000.00 USDT</b></div>
    <div class="kv"><span class="mu">First orders</span><b>20 buys · 20 sells</b></div>
    <div class="kv"><span class="mu">BTC bought at market now</span><b>0.0530 BTC</b></div>
    <div class="kv"><span class="mu">Stop at loss</span><b class="dn">−$600.00</b></div>
    <div class="kv"><span class="mu">Take profit</span><b class="up">+$450.00</b></div>
  </div>
  <div class="card" style="padding:12px 14px;display:flex;flex-direction:column;gap:10px;font-size:12.5px">
    <label style="display:flex;gap:10px;align-items:flex-start"><span style="width:20px;height:20px;border-radius:6px;background:{C['blue']};display:grid;place-items:center;flex:none">{ic('check',14,'#06101f',2.6)}</span>I understand this bot can lose money, including if BTC falls below 43,000.</label>
    <label style="display:flex;gap:10px;align-items:flex-start"><span style="width:20px;height:20px;border-radius:6px;background:{C['blue']};display:grid;place-items:center;flex:none">{ic('check',14,'#06101f',2.6)}</span>Real funds on Binance. This is not paper trading.</label>
  </div>
  <div style="margin-top:auto" class="row"><span class="mode live">LIVE</span><span class="mu" style="font-size:12px">Hold to launch · 1.5 s</span></div>
  <div class="btn" style="margin-bottom:34px;background:linear-gradient(90deg,{C['blue']} 62%,#3f6fb8 62%)">{ic('bolt',18,'#06101f')} Hold to launch bot</div>
</div>''')

# 18 bot control centre
def s18():
    log = [("07:02:14", "BUY 0.0027 BTC @ 47,000.00", "Grid line 20 · price traded through", "up"), ("06:41:03", "SELL 0.0027 BTC @ 47,200.00", "Grid line 21 · +$0.29 after fees", "dn"),
           ("06:12:40", "Order moved", "Exchange rejected post-only · re-placed", "mu"), ("05:55:09", "BUY 0.0027 BTC @ 46,800.00", "Grid line 19", "up")]
    lg = "".join(f'<div style="display:flex;gap:10px;padding:8px 0;border-bottom:1px solid {C["line"]}"><span class="m mu" style="font-size:11px;width:54px;flex:none">{t}</span><div><div class="m {c}" style="font-size:12px">{a}</div><div class="mu" style="font-size:11px;margin-top:1px">Why: {w}</div></div></div>' for t, a, w, c in log)
    return screen(f'''{hdr("Grid · BTC/USDT", "Running 6d 14h", "back", '<span class="mode live" style="align-self:center">LIVE</span>')}
<div class="body" style="gap:10px">
  <div class="card"><div class="row"><div><div class="lab">Total P&amp;L</div><div class="m dn" style="font:600 24px PlexMono;margin-top:2px">{usd(GRID['total'],2,True)}</div></div><div style="text-align:right;font-size:12px" class="m"><div class="up">Grid {usd(GRID['grid_profit'],2,True)}</div><div class="dn">Unrealised {usd(GRID['unreal'],2,True)}</div><div class="mu">Fees {usd(GRID['fees'])}</div></div></div>
    <div style="margin:10px -4px 0">{candle_chart(BTC_1H[-30:], 334, 130, 0, last=47189.33, grid=(43000, 51000, 40), labels=True, ema=False, window=(45900, 47900))}<div class="row m" style="font-size:10.5px;margin-top:6px"><span class="mu">Grid lines every $200</span><span class="bl">12 open buy · 18 open sell</span></div></div></div>
  <div class="row" style="gap:8px"><div class="btn g" style="flex:1;height:42px">{ic('pause',17)} Pause</div><div class="btn g" style="flex:1;height:42px">{ic('gear',17)} Edit</div><div class="btn r" style="flex:1;height:42px">{ic('stop',16,'#1d0609')} Stop</div></div>
  <div class="card" style="padding:6px 14px"><div class="row" style="padding:6px 0 2px"><span class="lab">Execution log</span><span class="mu" style="font-size:11px">58 trades</span></div>{lg}</div>
</div>''', "Bots")

# 19 alerts / incidents
def s19():
    a = [("wifi", C["red"], "Exchange connection lost", "Binance API timed out 3 times. All bots paused automatically; open orders kept on the exchange.", "06:58 · resolved 07:01", "r"),
         ("alert", C["amber"], "Stale price feed", "SOL price older than 20 s. Signal bot skipped one entry.", "05:40", "a"),
         ("x", C["red"], "Order rejected", "Post-only grid order would have taken liquidity. Re-placed one tick lower 0.4 s later.", "Yesterday", "r"),
         ("check", C["teal"], "Take-profit filled", "DCA cycle 4 closed +$11.20 after fees.", "Yesterday", "t"),
         ("bell", C["blue"], "Price alert", "BTC crossed 47,000.", "Today 06:47", "b")]
    rows = "".join(f'<div class="card" style="padding:12px 14px;display:flex;gap:12px"><div class="ib" style="background:{c}1f;flex:none">{ic(i,19,c)}</div><div style="flex:1"><div class="row"><b style="font:600 13.5px Plex">{t}</b></div><div class="mu" style="font-size:12px;line-height:1.4;margin-top:3px">{d}</div><div class="dim m" style="font-size:10.5px;margin-top:6px">{tm}</div></div></div>' for i, c, t, d, tm, k in a)
    return screen(f'''{hdr("Alerts", "Incidents and fills", None, f'<div class="ib">{ic("gear",19)}</div>')}
<div class="body" style="gap:9px">
  <div style="display:flex;gap:6px"><span class="chip on">All</span><span class="chip r">Incidents 3</span><span class="chip">Fills</span><span class="chip">Price</span></div>
  {rows}
</div>''', "Home")

# 20 account / emergency
def s20():
    return screen(f'''{hdr("Account", "Arjun Rao · arjun@example.com")}
<div class="body" style="gap:10px">
  <div class="card" style="border-color:rgba(255,107,120,.45);background:rgba(255,107,120,.06)"><div class="row"><div style="display:flex;gap:11px;align-items:center"><div class="ib" style="background:{C['red']}">{ic('stop',18,'#1d0609')}</div><div><div style="font:600 15px Plex">Emergency stop</div><div class="mu" style="font-size:12px">Pause all bots and cancel open orders</div></div></div></div>
    <div class="btn r" style="margin-top:12px;height:44px">Stop everything</div></div>
  <div class="card" style="padding:0 14px">
    <div class="li">{ic('key',20,C['teal'])}<div style="flex:1"><div style="font-size:13.5px">Binance API key</div><div class="mu" style="font-size:11.5px">Read + spot trade · no withdrawals</div></div><span class="chip t">Healthy</span></div>
    <div class="li">{ic('lock',20,C['mute'])}<div style="flex:1"><div style="font-size:13.5px">Face ID for launches and stops</div></div><span class="toggle on"></span></div>
    <div class="li">{ic('flask',20,C['amber'])}<div style="flex:1"><div style="font-size:13.5px">Paper account</div><div class="mu" style="font-size:11.5px">$9,981.40 virtual</div></div>{ic('chev',18,C['mute'])}</div>
    <div class="li">{ic('bell',20,C['mute'])}<div style="flex:1"><div style="font-size:13.5px">Alerts</div><div class="mu" style="font-size:11.5px">Incidents, fills, price</div></div>{ic('chev',18,C['mute'])}</div>
    <div class="li">{ic('doc',20,C['mute'])}<div style="flex:1"><div style="font-size:13.5px">Tax export</div><div class="mu" style="font-size:11.5px">All fills as CSV</div></div>{ic('chev',18,C['mute'])}</div>
  </div>
  <p class="dim" style="font-size:11px;line-height:1.45">CryptoBot never holds your funds. Funds stay on your exchange; the app only places orders you allowed.</p>
</div>''', "Account")

SCREENS = [("S01-welcome", s01), ("S02-connect-exchange", s02), ("S03-portfolio", s03), ("S04-markets", s04), ("S05-pair-chart", s05),
           ("S06-order-book", s06), ("S07-positions", s07), ("S08-order-history", s08), ("S09-my-bots", s09), ("S10-strategy", s10),
           ("S11-grid-config", s11), ("S12-dca-config", s12), ("S13-signal-config", s13), ("S14-risk-limits", s14), ("S15-backtest-setup", s15),
           ("S16-backtest-results", s16), ("S17-launch-review", s17), ("S18-bot-control", s18), ("S19-alerts", s19), ("S20-account", s20)]

# ---- extra state screens for the boards -----------------------------------------------------
def _sheet(inner, under):
    return under.replace('<div class="home"></div></section>', f'''<div style="position:absolute;inset:0;background:rgba(3,6,10,.62)"></div>
<div style="position:absolute;left:0;right:0;bottom:0;background:{C['s1']};border-radius:22px 22px 0 0;border-top:1px solid {C['line']};padding:12px 20px 38px">
<div style="width:38px;height:5px;border-radius:3px;background:{C['line']};margin:0 auto 16px"></div>{inner}</div><div class="home"></div></section>''')

def s21():  # stop options: pause, stop & cancel, close positions
    def opt(on, t, d, col=None):
        dot = f'<span style="width:20px;height:20px;border-radius:50%;border:6px solid {C["blue"]};flex:none"></span>' if on else f'<span style="width:20px;height:20px;border-radius:50%;border:1.5px solid {C["mute"]};flex:none"></span>'
        return f'<div class="li" style="align-items:flex-start">{dot}<div style="flex:1"><div style="font:600 14px Plex;{"color:"+col if col else ""}">{t}</div><div class="mu" style="font-size:12px;line-height:1.4;margin-top:2px">{d}</div></div></div>'
    inner = f'''<b style="font:600 19px Plex">What should happen to this bot?</b>
    <div class="card" style="margin-top:14px;padding:2px 14px">
      {opt(False, "Pause", "No new orders. 30 open orders stay on Binance and can still fill.")}
      {opt(True, "Stop and cancel orders", "Cancels 30 open orders. You keep 0.0612 BTC and 1,986.20 USDT; nothing is sold.")}
      {opt(False, "Stop and close position", "Then reviews a market sell of 0.0612 BTC (≈ $2,888). Price can move while it fills.", C['red'])}
    </div>
    <p class="mu" style="font-size:11.5px;line-height:1.45;margin-top:10px">If Binance is unreachable, cancellations are retried; they are not guaranteed until the exchange confirms.</p>
    <div class="btn r" style="margin-top:12px;height:52px;font-size:16px">Stop and cancel 30 orders</div><div class="btn o" style="margin-top:8px;height:52px;font-size:16px">Keep running</div>'''
    return _sheet(inner, s18())

def s25():  # connection verified
    steps = [("Connect", True), ("Permissions", True), ("Test", True), ("Trade", False)]
    st = "".join(f'<div style="flex:1;text-align:center"><div style="width:30px;height:30px;border-radius:50%;margin:0 auto;display:grid;place-items:center;background:{C["teal"] if d else C["s2"]};color:#06101f">{ic("check",16,"#06101f",2.6) if d else f"<b style=color:{C["ice"]};font-size:13px>{i+1}</b>"}</div><div class="mu" style="font-size:11px;margin-top:6px">{n}</div></div>' for i, (n, d) in enumerate(steps))
    return screen(f'''{hdr("Binance connected", "Step 3 of 4 · connection test", "back")}
<div class="body" style="gap:10px">
  <div style="display:flex;gap:4px;padding:4px 0 6px">{st}</div>
  <div class="card"><div class="row"><div style="display:flex;gap:10px;align-items:center"><i style="width:10px;height:10px;border-radius:50%;background:{C['teal']};box-shadow:0 0 0 4px rgba(53,212,176,.18)"></i><b style="font:600 15px Plex">Connection healthy</b></div><span class="m mu" style="font-size:12px">142 ms</span></div>
    <div class="kv" style="margin-top:8px"><span class="mu">Last successful sync</span><b>07:04:12 ET</b></div>
    <div class="kv"><span class="mu">Balances read</span><b>4 assets · $18,418.61</b></div>
    <div class="kv"><span class="mu">Test order</span><b>placed and cancelled</b></div></div>
  <div class="card" style="padding:4px 14px"><div class="lab" style="padding-top:10px">This key can</div>
    <div class="li">{ic('check',18,C['teal'])}<span style="flex:1;font-size:13.5px">Read balances and orders</span></div>
    <div class="li">{ic('check',18,C['teal'])}<span style="flex:1;font-size:13.5px">Place and cancel spot orders</span></div>
    <div class="li">{ic('x',18,C['red'])}<span style="flex:1;font-size:13.5px">Withdraw funds · not requested</span></div>
    <div class="li">{ic('x',18,C['red'])}<span style="flex:1;font-size:13.5px">Futures, margin, transfers</span></div></div>
  <div class="row" style="gap:8px"><span class="mode paper">PAPER</span><span class="mu" style="font-size:12px;flex:1">stays your default until you switch a bot to</span><span class="mode live">LIVE</span></div>
  <div style="flex:1"></div>
  <div class="btn" style="height:52px">Enable live trading</div>
  <div class="btn o" style="height:48px;margin-bottom:34px;color:{C['red']}">Revoke access</div>
</div>''')

def s22():  # empty bots, paper mode
    return screen(f'''{hdr("My bots", "Paper account · $10,000 virtual", None, '<span class="mode paper" style="align-self:center">PAPER</span>')}
<div class="body" style="align-items:center;text-align:center;justify-content:center;gap:14px;padding-bottom:60px">
  <div style="width:120px;height:120px;border-radius:30px;background:{C['s1']};border:1px dashed {C['line']};display:grid;place-items:center">{ic('bot',54,C['blue'],1.4)}</div>
  <b style="font:600 20px Plex">No bots yet</b>
  <p class="mu" style="font-size:13.5px;line-height:1.5;max-width:290px">Start in paper mode. Your first bot trades live prices with virtual money, so mistakes cost nothing.</p>
  <div class="btn" style="width:100%;margin-top:6px">{ic('plus',18,'#06101f')} Create a paper bot</div>
  <div class="btn o" style="width:100%">See how grid bots work</div>
</div>''', "Bots")

def s23():  # connection lost banner
    s = s03()
    banner = f'<div style="margin:0 16px 10px;padding:10px 12px;border-radius:11px;background:rgba(255,107,120,.12);border:1px solid rgba(255,107,120,.4);display:flex;gap:10px;font-size:12.5px;line-height:1.4">{ic("wifi",20,C["red"])}<span><b>Binance unreachable · 41 s.</b> All bots paused. Open orders stay on the exchange. Retrying…</span></div>'
    return s.replace('<div class="body">', banner + '<div class="body">', 1)

def s24():  # emergency stop confirm
    inner = f'''<div style="text-align:center"><div style="width:64px;height:64px;border-radius:50%;background:{C['red']};display:grid;place-items:center;margin:0 auto">{ic('stop',28,'#1d0609')}</div>
    <b style="font:600 20px Plex;display:block;margin-top:14px">Stop everything?</b>
    <p class="mu" style="font-size:13.5px;line-height:1.5;margin-top:8px">Pauses 2 live bots and cancels 41 open orders on Binance. Your coins are not sold.</p></div>
    <div class="card" style="margin-top:14px;padding:6px 14px"><div class="kv"><span class="mu">Bots paused</span><b>2</b></div><div class="kv"><span class="mu">Orders cancelled</span><b>41</b></div><div class="kv"><span class="mu">Coins sold</span><b>none</b></div></div>
    <div class="btn r" style="margin-top:16px">Confirm with Face ID</div><div class="btn o" style="margin-top:8px">Cancel</div>'''
    return _sheet(inner, s20())

SCREENS += [("S25-connection-test", s25), ("S21-stop-bot", s21), ("S22-empty-paper", s22), ("S23-connection-lost", s23), ("S24-emergency-stop", s24)]
