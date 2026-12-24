"""The 14 CryptoBot Behance boards (3200 px wide): a financial intelligence report."""
from ui import *
from screens import LOGO, BOT_PNL

CSS = f"""
.board{{width:3200px;height:1800px;position:relative;overflow:hidden;background:{C['bg']};color:{C['ice']};padding:128px}}
.board.light{{background:#E9EFF8;color:#0B1018}}
.board::before{{content:'';position:absolute;inset:0;background-image:linear-gradient({C['line']}55 1px,transparent 1px),linear-gradient(90deg,{C['line']}55 1px,transparent 1px);background-size:128px 128px;opacity:.35;pointer-events:none}}
.board.light::before{{background-image:linear-gradient(#0B10180f 1px,transparent 1px),linear-gradient(90deg,#0B10180f 1px,transparent 1px)}}
.board > *{{position:relative}}
.rh{{position:absolute;top:64px;left:128px;right:128px;display:flex;justify-content:space-between;font:500 26px PlexMono;letter-spacing:.08em;color:{C['dim']};text-transform:uppercase}}
.rf{{position:absolute;bottom:56px;left:128px;right:128px;display:flex;justify-content:space-between;font:400 24px Plex;color:{C['dim']}}}
.light .rh,.light .rf{{color:#5D6B80}}
.kick{{font:500 30px PlexMono;letter-spacing:.1em;color:{C['blue']};text-transform:uppercase}}
.h1{{font:600 116px/1.02 Plex;letter-spacing:-.035em}}
.h2{{font:600 84px/1.05 Plex;letter-spacing:-.03em}}
.lead{{font:400 38px/1.45 Plex;color:{C['mute']}}}
.light .lead{{color:#3d4a5e}}
.ann{{font:400 30px/1.45 Plex;color:{C['mute']}}}
.ann b{{color:{C['ice']};font-weight:600}}
.light .ann b{{color:#0B1018}}
.num{{font:500 30px PlexMono;color:{C['blue']}}}
.phone{{position:absolute;border-radius:74px;padding:14px;background:#1a2230;box-shadow:0 0 0 2px #2a3446,0 60px 120px rgba(0,0,0,.55)}}
.phone img{{display:block;border-radius:60px}}
.panel{{background:{C['s1']};border:1px solid {C['line']};border-radius:28px}}
.light .panel{{background:#fff;border-color:#cfd9e8}}
.tag{{display:inline-flex;align-items:center;gap:12px;font:500 26px PlexMono;padding:12px 20px;border-radius:12px;border:1px solid {C['line']};color:{C['ice']}}}
.callout{{position:absolute;display:flex;align-items:flex-start;gap:18px;width:520px}}
.callout i{{flex:none;width:44px;height:44px;border-radius:50%;background:{C['blue']};color:#06101f;font:600 24px PlexMono;display:grid;place-items:center;font-style:normal}}
.callout .line{{position:absolute;height:2px;background:{C['blue']};opacity:.6}}
"""

def phone(name, x, y, w=600, rot=0, z=1):
    h = w * 844 / 390
    return (f'<div class="phone" style="left:{x}px;top:{y}px;width:{w+28}px;transform:rotate({rot}deg);z-index:{z}">'
            f'<img src="out/screens/{name}.png" width="{w}" height="{h:.0f}"></div>')

def crop(name, x, y, sx, sy, sw, sh, scale=2.2, r=28):
    """Enlarged frameless crop of a screen region (sx..sy in 390-pt screen coordinates)."""
    W, H = sw * scale, sh * scale
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{W:.0f}px;height:{H:.0f}px;border-radius:{r}px;overflow:hidden;'
            f'border:1px solid {C["line"]};box-shadow:0 40px 90px rgba(0,0,0,.45)">'
            f'<img src="out/screens/{name}.png" style="position:absolute;width:{390*scale:.0f}px;left:{-sx*scale:.0f}px;top:{-sy*scale:.0f}px"></div>')

def board(n, title, inner, cls=""):
    return (f'<section class="board {cls}"><div class="rh"><span>CryptoBot · Product report</span><span>{n:02d} / 14 · {title}</span></div>{inner}'
            f'<div class="rf"><span>Concept app · prices: {SNAP} snapshot · candles, balances and bot results simulated</span><span>Concept &amp; art direction: Purnananda Mishra</span></div></section>')

def callout(n, x, y, title, text, w=520, rel=False):
    pos = 'position:relative;' if rel else f'left:{x}px;top:{y}px;'
    return f'<div class="callout" style="{pos}width:{w}px"><i>{n}</i><div class="ann"><b>{title}</b><br>{text}</div></div>'

# 01 cover
def b01():
    times = [(0, "13 Dec"), (18, "16 Dec"), (36, "19 Dec"), (54, "22 Dec")]
    return board(1, "Control in volatility", f'''
<div style="position:absolute;left:160px;top:200px;width:1300px">
  <div style="display:flex;align-items:center;gap:26px">{LOGO(96)}<span style="font:600 64px Plex;letter-spacing:-.02em">CryptoBot</span></div>
  <div class="h1" style="margin-top:96px;font-size:152px;line-height:1.02">Automate<br>execution.<br><span class="bl">Keep control.</span></div>
  <p class="lead" style="margin-top:44px;width:1100px">Brand, product and interface design for an automated spot-trading app built for a bear market: bots that explain every order and stop when you say so.</p>
  <div style="display:flex;gap:16px;margin-top:50px"><span class="tag">Self-initiated concept</span><span class="tag">Grid · DCA · Signal</span><span class="tag">Paper trading first</span></div>
</div>
<div class="panel" style="position:absolute;left:1420px;top:200px;width:1620px;height:1400px;padding:56px;overflow:hidden">
  <div class="kick" style="color:{C['mute']}">BTC / USDT · Binance spot · 4H · 13–23 Dec 2026</div><div class="m" style="font:600 104px PlexMono;letter-spacing:-.04em;margin-top:14px">47,189.33</div>
  <div style="display:flex;gap:28px;font:500 36px PlexMono;margin-top:6px"><span class="up">+4.06% 24h</span><span class="dn">−22.95% 30d</span><span class="mu">23 Dec 07:00 ET</span></div>
  <div style="margin:44px -10px 0">{candle_chart(BTC_4H, 1520, 980, 150, last=47189.33, fs=26, times=times, cross=44)}</div>
</div>''')

# 02 problem / principles
def b02():
    pr = [("Explain every order", "Each fill carries the rule that caused it. No black box."), ("Risk before reward", "Stops, loss limits and capital caps are set before a bot can launch."),
          ("Paper first", "Live prices, virtual money. Going live is a separate, deliberate step."), ("Honest numbers", "Fees, slippage and a buy-and-hold benchmark sit next to every result.")]
    cards = "".join(f'<div class="panel" style="padding:52px;height:420px"><div class="num">0{i+1}</div><div style="font:600 48px/1.15 Plex;margin-top:34px">{t}</div><p class="ann" style="margin-top:22px">{d}</p></div>' for i, (t, d) in enumerate(pr))
    stats = [("−22.95%", "BTC, 30 days to 23 Dec 2026"), ("27", "Fear & greed index · fear"), ("0", "withdrawal permissions ever requested")]
    st = "".join(f'<div><div class="m dn" style="font:600 92px PlexMono;letter-spacing:-.04em{";color:"+C["ice"] if i==1 else ""}">{a}</div><div class="ann" style="margin-top:8px">{b}</div></div>' for i, (a, b) in enumerate(stats))
    return board(2, "Trading without guesswork", f'''
<div class="kick" style="margin-top:110px">The problem</div>
<div class="h2" style="margin-top:28px;width:2200px">Most trading bots sell automation as passive income. In a falling market, people need the opposite: control, clarity and a way out.</div>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:80px;margin-top:90px;width:1800px">{st}</div>
<div style="position:absolute;right:128px;top:560px;width:1100px"><div class="lab" style="font-size:24px;margin-bottom:16px">BTC daily close · 24 Nov – 23 Dec 2026</div>{line_chart([BTC_30D], 1100, 300, [C['red']])}<div class="row m" style="font-size:24px;color:{C['dim']};margin-top:10px"><span>61,246</span><span>47,189</span></div></div>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:40px;position:absolute;left:128px;right:128px;bottom:170px">{cards}</div>
''')

# 03 identity
def b03():
    pal = [("Midnight", C["bg"], "#0B1018"), ("Terminal", C["s1"], "#141E2C"), ("Ice", C["ice"], "#E9EFF8"), ("Execution blue", C["blue"], "#5B9DFF"), ("Gain teal", C["teal"], "#35D4B0"), ("Loss red", C["red"], "#FF6B78")]
    sw = "".join(f'<div><div style="height:260px;border-radius:24px;background:{c};border:1px solid #cfd9e8"></div><div style="font:600 30px Plex;margin-top:18px">{n}</div><div class="m" style="font-size:26px;color:#5D6B80">{h}</div></div>' for n, c, h in pal)
    icons = "".join(f'<div style="width:110px;height:110px;border-radius:24px;background:#fff;border:1px solid #cfd9e8;display:grid;place-items:center">{ic(i,52,"#0B1018",1.6)}</div>' for i in ["grid", "dca", "signal", "shield", "stop", "pause", "key", "bell", "chart", "flask"])
    return board(3, "Engineered identity", f'''
<div style="position:absolute;left:128px;top:210px;width:1160px">
  <div class="kick">Identity</div>
  <div class="h2" style="margin-top:24px">A cursor that waits for your command.</div>
  <p class="lead" style="margin-top:30px">The mark is a C drawn as an open bracket with a terminal cursor: the bot executes, but the next instruction is always yours.</p>
  <div style="display:flex;gap:40px;align-items:center;margin-top:70px">{LOGO(260)}{LOGO(260, "#0B1018").replace('stroke="#06101f"','stroke="#5B9DFF"').replace('fill="#06101f"','fill="#5B9DFF"')}</div>
  <div style="display:flex;align-items:center;gap:22px;margin-top:60px">{LOGO(84)}<span style="font:600 80px Plex;letter-spacing:-.02em">CryptoBot</span></div>
  <div style="margin-top:70px;padding:36px;border-radius:24px;background:#0B1018;width:1060px">{candle_chart(BTC_1H[-24:], 990, 250, 50, last=47189.33, fs=18)}<div style="font:400 24px PlexMono;color:#8C9AB0;margin-top:14px">Chart semantics · teal up candle · red down candle · amber EMA 9 · blue EMA 21 · dashed last price</div></div>
</div>
<div style="position:absolute;left:1440px;top:210px;right:128px">
  <div style="display:grid;grid-template-columns:repeat(6,1fr);gap:26px">{sw}</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:60px;margin-top:80px">
    <div><div class="lab" style="font-size:24px;color:#5D6B80">Interface · IBM Plex Sans</div><div style="font:600 120px Plex;letter-spacing:-.03em;margin-top:10px">Aa Bb</div><div style="font:400 32px/1.4 Plex;color:#3d4a5e">Labels, navigation and every explanation a bot gives.</div></div>
    <div><div class="lab" style="font-size:24px;color:#5D6B80">Numbers · IBM Plex Mono</div><div class="m" style="font:500 120px PlexMono;letter-spacing:-.04em;margin-top:10px">47,189</div><div style="font:400 32px/1.4 Plex;color:#3d4a5e">Tabular figures, so live prices never shift the layout.</div></div>
  </div>
  <div style="display:flex;gap:22px;margin-top:70px;flex-wrap:wrap">{icons}</div>
  <div style="display:flex;gap:30px;margin-top:60px;font:500 28px PlexMono"><span style="color:#0f9e7f">▲ +4.06% gain · teal + sign</span><span style="color:#d93c4b">▼ −22.95% loss · red + sign</span><span style="color:#5D6B80">colour is never the only signal</span></div>
</div>''', "light")

# 04 exposure
def b04():
    return board(4, "Know your exposure", f'''
<div style="position:absolute;left:128px;top:230px;width:1000px">
  <div class="kick">Portfolio</div>
  <div class="h2" style="margin-top:24px">One number you can trust, and the three that explain it.</div>
  <p class="lead" style="margin-top:30px">Equity is reconciled to the cent: coins at the snapshot price, money inside bots, and free balance that no bot can touch.</p>
  <div class="panel" style="margin-top:60px;padding:44px">
    <div class="kv" style="font-size:32px;padding:18px 0"><span class="mu">USDT 7,912.40 × 1.00</span><b style="font-size:32px">$7,912.40</b></div>
    <div class="kv" style="font-size:32px;padding:18px 0"><span class="mu">BTC 0.145 × 47,189.33</span><b style="font-size:32px">$6,842.45</b></div>
    <div class="kv" style="font-size:32px;padding:18px 0"><span class="mu">ETH 1.80 × 1,518.09</span><b style="font-size:32px">$2,732.56</b></div>
    <div class="kv" style="font-size:32px;padding:18px 0"><span class="mu">SOL 16 × 58.20</span><b style="font-size:32px">$931.20</b></div>
    <div class="kv" style="font-size:36px;padding:22px 0 4px;border:0"><span>Total equity</span><b style="font-size:40px;color:{C['blue']}">{usd(EQUITY)}</b></div>
  </div>
</div>
{phone("S03-portfolio", 1340, 230, 600)}
{phone("S23-connection-lost", 2140, 300, 560, 0)}
{callout(1, 1340, 1560, "Benchmark built in", "The dashed line is what holding BTC did: −22.95%.", 760)}
{callout(2, 2140, 1560, "Fails safely", "If the exchange drops, bots pause and say so.", 760)}''')

# 05 read the market
def b05():
    times = [(0, "21 Dec 08:00"), (12, "21 Dec 20:00"), (24, "22 Dec 08:00"), (36, "22 Dec 20:00")]
    return board(5, "Read the market", f'''
<div style="position:absolute;left:160px;top:200px;width:700px">
  <div class="kick">Markets</div>
  <div class="h2" style="margin-top:24px;font-size:76px">Price, depth and flow on one thumb.</div>
  <p class="ann" style="margin-top:30px;font-size:36px">Watchlist, a candlestick chart with EMA 9/21 and volume, and an order book ordered around a one-cent spread.</p>
</div>
{phone("S04-markets", 160, 820, 380)}
<div class="panel" style="position:absolute;left:900px;top:200px;width:1500px;height:1400px;padding:44px">
  <div class="row"><div><div class="kick" style="color:{C['mute']}">BTC / USDT · 1H · 21–23 Dec 2026 · Binance spot</div><div class="m" style="font:600 76px PlexMono;letter-spacing:-.03em;margin-top:10px">47,189.33 <span class="up" style="font-size:40px">+4.06% 24h</span></div></div>
  <div style="display:flex;gap:14px"><span class="tag" style="color:{C['amber']}">EMA 9</span><span class="tag bl">EMA 21</span></div></div>
  <div style="margin-top:36px">{candle_chart(BTC_1H, 1410, 1040, 190, last=47189.33, fs=30, times=times, cross=30)}</div>
  <div class="ann" style="position:absolute;bottom:30px;left:44px;font-size:26px">Last price: public snapshot 23 Dec 2026 07:00 ET. Earlier candles are simulated to end at that price.</div>
</div>
{phone("S06-order-book", 2470, 230, 530)}
{callout(1, 2470, 1430, "Spread 0.01", "Asks above, bids below, depth bars to scale.", 600)}''')

# 06 positions
def b06():
    return board(6, "Every position accounted for", f'''
<div style="position:absolute;left:128px;top:220px;width:900px">
  <div class="kick">Positions &amp; orders</div>
  <div class="h2" style="margin-top:24px">Realised and unrealised, never blended.</div>
  <p class="lead" style="margin-top:30px">Average price, mark price, value and fees on every position. History shows which bot, or which human, placed each order.</p>
  <div style="display:flex;gap:40px;margin-top:70px">
    <div><div class="lab" style="font-size:24px">Unrealised</div><div class="m dn" style="font:600 76px PlexMono;margin-top:10px">−$1,123.76</div></div>
    <div><div class="lab" style="font-size:24px">Realised · 30d</div><div class="m up" style="font:600 76px PlexMono;margin-top:10px">+$127.68</div></div>
  </div>
  <div class="ann" style="margin-top:30px">Realised = grid profit $86.40 + DCA cycles $41.28.</div>
</div>
{phone("S07-positions", 1180, 260, 580, -3)}
{phone("S08-order-history", 1960, 200, 580, 2)}
''')

# 07 three engines (diagrams)
def b07():
    import random
    cs = BTC_1H
    lv = [46400, 46600, 46800, 47000, 47200]
    grid = candle_chart(cs[-36:], 820, 520, 0, labels=False, ema=False, fs=24, hlines=[(v, C["blue"], f"{v:,}") for v in lv],
                        marks=[(6, 46600, C["teal"], "buy"), (12, 46800, C["red"], "sell"), (19, 46600, C["teal"], "buy"), (27, 47000, C["red"], "sell"), (33, 47200, C["red"], "sell")])
    dd = []; px = 1602.4; rnd = random.Random(4)
    for i in range(36):
        t = i / 35; target = 1602.4 - 140 * min(1, t / .62) + max(0, t - .62) / .38 * 60
        o = px; px = target + rnd.gauss(0, 8); dd.append(dict(o=o, c=px, h=max(o, px) + abs(rnd.gauss(0, 6)), l=min(o, px) - abs(rnd.gauss(0, 6)), v=1))
    dca = candle_chart(dd, 820, 520, 0, labels=False, ema=False, fs=24, hlines=[(1553.30, C["amber"], "average entry 1,553.30"), (1581.26, C["blue"], "take profit +1.8% · 1,581.26")],
                       marks=[(0, 1602.4, C["teal"], "buy"), (8, 1562.34, C["teal"], "buy"), (15, 1523.28, C["teal"], "buy")])
    ss = []; px = 60.4; rnd = random.Random(9)
    for i in range(36):
        t = i / 35; target = 60.4 - 5.3 * min(1, t / .45) + max(0, t - .45) / .55 * 4.6
        o = px; px = target + rnd.gauss(0, .35); ss.append(dict(o=o, c=px, h=max(o, px) + abs(rnd.gauss(0, .25)), l=min(o, px) - abs(rnd.gauss(0, .25)), v=1))
    sig = candle_chart(ss, 820, 520, 0, labels=False, ema=True, fs=24, hlines=[(52.86, C["red"], "stop −4% · 52.86"), (58.36, C["teal"], "target +6% · 58.36")],
                       marks=[(17, 55.06, C["teal"], "buy"), (33, 58.36, C["blue"], "sell")])
    def col(icn, name, how, wins, loses, svg, colr, ex):
        return f'''<div class="panel" style="padding:44px;display:flex;flex-direction:column;gap:24px">
        <div style="display:flex;gap:22px;align-items:center"><div style="width:88px;height:88px;border-radius:22px;background:{colr}22;display:grid;place-items:center">{ic(icn,48,colr)}</div><div><div style="font:600 56px Plex">{name}</div><div class="m mu" style="font-size:24px">{ex}</div></div></div>
        <div style="border-radius:20px;background:{C['bg']};overflow:hidden;padding:10px">{svg}</div>
        <p class="ann" style="font-size:32px">{how}</p>
        <div class="ann" style="display:flex;gap:16px;font-size:32px">{ic('check',38,C['teal'])}<span><b>Wins:</b> {wins}</span></div>
        <div class="ann" style="display:flex;gap:16px;font-size:32px">{ic('alert',38,C['red'])}<span><b>Loses:</b> {loses}</span></div></div>'''
    return board(7, "Three engines, different logic", f'''
<div style="margin-top:70px"><div class="kick">Strategies · illustrative trade examples</div><div class="h2" style="margin-top:20px">Three engines. Each one says how it can lose.</div></div>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:44px;margin-top:56px">
  {col('grid','Grid','Five of 40 levels, $200 apart: buys below the price, sells one level above.','sideways, choppy ranges','price leaves the range and keeps falling',grid,C['blue'],'BTC/USDT · 1H')}
  {col('dca','DCA','Three filled buys pull the average to 1,553.30; one sell closes the whole position.','slow declines that recover','deep falls with no rebound; capital runs out',dca,C['teal'],'ETH/USDT · 4H')}
  {col('signal','Signal','Enters at 55.06 when RSI &lt; 30 and EMA 9 crosses EMA 21; exits at the +6% target.','clear, rule-based setups','false signals, gaps and stop slippage',sig,C['amber'],'SOL/USDT · 1H')}
</div>''')

# 08 build your own bot
def b08():
    return board(8, "Build your own bot", f'''
<div style="position:absolute;left:160px;top:200px;width:760px">
  <div class="kick">Bot builder</div>
  <div class="h2" style="margin-top:24px">Different engines, different questions.</div>
  <p class="ann" style="margin-top:30px;font-size:36px">Each strategy asks only for what it needs, then translates it into money: profit per grid after fees, capital a DCA ladder can use, slippage on a stop.</p>
</div>
{crop("S11-grid-config", 160, 960, 16, 498, 358, 180, 2.3, 30)}
{phone("S11-grid-config", 1060, 200, 600)}
{phone("S12-dca-config", 1760, 260, 560)}
{phone("S13-signal-config", 2420, 200, 600)}''')

# 09 risk before execution
def b09():
    perms = [("Read balances and orders", True, "requested"), ("Place and cancel spot orders", True, "requested"), ("Withdraw funds", False, "never requested"), ("Futures, margin, transfers", False, "not requested")]
    pr = "".join(f'<div class="row" style="padding:24px 0;border-bottom:1px solid {C["line"]};font-size:34px"><span style="display:flex;gap:18px;align-items:center">{ic("check" if ok else "x",40,C["teal"] if ok else C["red"])}{t}</span><span class="m {"up" if ok else "dn"}" style="font-size:28px">{s}</span></div>' for t, ok, s in perms)
    steps = "".join(f'<span class="tag" style="{"border-color:"+C["teal"]+";color:"+C["teal"] if i<3 else ""}">{i+1} · {t}</span>' for i, t in enumerate(["Connect", "Permissions", "Test", "Enable trading"]))
    return board(9, "Risk before execution", f'''
<div style="position:absolute;left:160px;top:200px;width:1300px">
  <div class="kick">Exchange trust &amp; safety</div>
  <div class="h2" style="margin-top:24px">Connect, check, then decide how it stops.</div>
  <div style="display:flex;gap:18px;margin-top:50px">{steps}</div>
  <div class="panel" style="margin-top:56px;padding:48px;width:1180px">
    <div class="row"><b style="font:600 44px Plex">Binance API key</b><span class="tag" style="color:{C['teal']};border-color:{C['teal']}">Healthy · synced 07:04:12 ET</span></div>
    {pr}
    <div class="row" style="margin-top:30px;font-size:30px"><span class="mu">Keys with withdrawal rights are refused at connection.</span><span class="dn" style="font-weight:600">Revoke access</span></div>
  </div>
</div>
{phone("S25-connection-test", 1600, 220, 540, -2)}
{phone("S14-risk-limits", 2300, 260, 540, 2)}''')

# 10 backtest
def b10():
    rows = [("Start capital", "$1,000.00", "$1,000.00"), ("Ending equity", "$968.00", "$770.50"), ("Net return", "−3.20%", "−22.95%"), ("Fees + slippage", "$8.00", "$1.00"), ("Max drawdown", "−11.40%", "−27.80%"), ("Trades", "212", "1"), ("Period", "1 Oct – 22 Dec", "same dates")]
    tb = "".join(f'<div style="display:grid;grid-template-columns:1.2fr 1fr 1fr;padding:20px 0;border-bottom:1px solid {C["line"]};font-size:32px"><span class="mu">{a}</span><b class="m" style="font-weight:500">{b}</b><span class="m mu">{d}</span></div>' for a, b, d in rows)
    return board(10, "Test before you trade", f'''
<div style="position:absolute;left:160px;top:200px;width:1500px">
  <div class="kick">Backtesting</div>
  <div class="h2" style="margin-top:24px">A backtest that admits it lost.</div>
  <div class="panel" style="margin-top:50px;padding:44px">
    <div class="row"><div><div class="lab" style="font-size:24px">Grid bot · BTC/USDT</div><div class="m" style="font:600 72px PlexMono">$968.00 <span class="dn" style="font-size:38px">−3.20%</span></div></div><div style="text-align:right"><div class="lab" style="font-size:24px">Buy &amp; hold BTC · benchmark</div><div class="m mu" style="font:600 72px PlexMono">$770.50 <span class="dn" style="font-size:38px">−22.95%</span></div></div></div>
    <div style="margin-top:30px">{line_chart([BT_BOT, BT_HODL], 1410, 560, [C['blue'], C['mute']], dash=[None, '14 12'], zero=1000)}</div>
    <div class="row m" style="font-size:24px;color:{C['mute']};margin-top:12px"><span>1 Oct</span><span>bot solid · benchmark dashed · $1,000 start grey</span><span>22 Dec</span></div>
  </div>
</div>
<div style="position:absolute;left:1760px;top:330px;width:1280px">
  <div style="display:grid;grid-template-columns:1.2fr 1fr 1fr;padding:0 0 16px;font:500 24px PlexMono;color:{C['dim']};text-transform:uppercase;letter-spacing:.08em"><span>Metric</span><span>Grid bot</span><span>Hold BTC</span></div>
  {tb}
  <p class="ann" style="margin-top:36px;font-size:30px">Simulated on 1-minute candles with 0.10% fee and 0.05% slippage per fill. A smaller loss than the benchmark is still a loss; the app never shows it as profit.</p>
</div>''')

# 11 control centre
def b11():
    return board(11, "The bot control centre", f'''
{phone("S09-my-bots", 128, 230, 560)}
{phone("S18-bot-control", 800, 300, 560)}
{phone("S21-stop-bot", 1472, 230, 560)}
<div style="position:absolute;left:2200px;top:230px;width:870px">
  <div class="kick">Control</div>
  <div class="h2" style="margin-top:24px">Pause, edit or stop. Always one tap away.</div>
  <p class="lead" style="margin-top:30px">Every log line says why the bot acted. Stopping asks one question that matters: keep your coins, or sell them at market.</p>
  <div class="panel" style="margin-top:60px;padding:40px">
    <div class="m" style="font-size:28px;color:{C['mute']}">07:02:14</div><div class="m up" style="font-size:34px;margin-top:6px">BUY 0.0027 BTC @ 47,000.00</div><div class="ann" style="margin-top:8px">Why: grid line 20 · price traded through</div>
  </div>
</div>''')

# 12 when things go wrong
def b12():
    return board(12, "When things go wrong", f'''
<div style="position:absolute;left:160px;top:200px;width:1000px">
  <div class="kick">States &amp; incidents</div><div class="h2" style="margin-top:24px">Designed for the bad day, not the demo.</div>
  <p class="ann" style="margin-top:30px;font-size:36px">Connection loss, stale prices, rejected orders and a stop that says exactly what it will and will not do.</p>
</div>
{crop("S23-connection-lost", 160, 840, 0, 104, 390, 62, 2.6, 26)}
{crop("S19-alerts", 160, 1060, 16, 152, 358, 210, 2.2, 26)}
{phone("S21-stop-bot", 1240, 200, 600)}
{phone("S24-emergency-stop", 1960, 260, 560)}
<div style="position:absolute;left:2640px;top:300px;width:420px;display:flex;flex-direction:column;gap:44px">
  {callout(1,0,0,"Pause","No new orders; open orders can still fill.",420,True)}
  {callout(2,0,0,"Stop &amp; cancel","Cancels orders, sells nothing.",420,True)}
  {callout(3,0,0,"Close position","A separate, reviewed market sell.",420,True)}
  {callout(4,0,0,"No false promises","During an outage, cancels are retried, not guaranteed.",420,True)}
</div>''')

# 13 mockups
def b13():
    return board(13, "Precision in your pocket", f'''
<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 68% 45%,#16243a 0%,{C['bg']} 62%)"></div>
<div style="position:absolute;left:160px;top:200px;width:900px">
  <div class="kick">In use</div>
  <div class="h2" style="margin-top:24px">Built for the 7 a.m. check.</div>
  <p class="lead" style="margin-top:30px">Price, bots and risk in under ten seconds, before the market moves again.</p>
  <div style="display:flex;gap:16px;margin-top:50px;flex-wrap:wrap"><span class="tag">25 screens</span><span class="tag">3 strategies</span><span class="tag">8 incident states</span></div>
</div>
{phone("S05-pair-chart", 1180, 330, 500, -6, 1)}
{phone("S03-portfolio", 1780, 150, 640, 0, 3)}
{phone("S18-bot-control", 2500, 330, 500, 6, 1)}''')

# 14 closing
def b14():
    return board(14, "Automation without illusion", f'''
<div style="position:absolute;left:160px;top:200px;width:1600px">
  <div style="display:flex;align-items:center;gap:26px">{LOGO(96)}<span style="font:600 64px Plex;letter-spacing:-.02em">CryptoBot</span></div>
  <div class="h1" style="margin-top:80px">A bot should make you calmer, not richer overnight.</div>
  <p class="lead" style="margin-top:36px;width:1450px">CryptoBot is a self-initiated concept. It is not a real product, not financial advice and does not trade.</p>
</div>
{crop("S18-bot-control", 160, 1080, 16, 425, 358, 210, 1.9, 26)}
{crop("S16-backtest-results", 900, 1080, 16, 108, 358, 230, 1.9, 26)}
<div class="panel" style="position:absolute;right:160px;top:200px;width:1100px;padding:56px">
  <div class="lab" style="font-size:24px">Data methodology</div>
  <p class="ann" style="margin-top:18px">Spot prices: public snapshot of 23 Dec 2026, 07:00 ET. BTC $47,189.33, ETH $1,518.09, XRP $0.76, USDT $1.00 (Fortune) and SOL ≈ $58 (CoinMarketCap). Candles, order book, balances, bot results and backtests are simulated and reconcile with those prices.</p>
  <div class="lab" style="font-size:24px;margin-top:40px">Scope</div>
  <p class="ann" style="margin-top:18px">Brand identity · product strategy · 25 iOS screens · data visualisation · Behance presentation</p>
  <div class="lab" style="font-size:24px;margin-top:40px">Type</div>
  <p class="ann" style="margin-top:18px">IBM Plex Sans and IBM Plex Mono (SIL Open Font License) · hand-built SVG charts</p>
  <div style="font:600 46px Plex;margin-top:56px">Concept &amp; art direction:<br>Purnananda Mishra</div>
</div>''')

BOARDS = [("01-cover", b01), ("02-trading-without-guesswork", b02), ("03-identity", b03), ("04-portfolio", b04), ("05-read-the-market", b05),
          ("06-positions", b06), ("07-three-engines", b07), ("08-build-a-bot", b08), ("09-risk", b09), ("10-backtest", b10),
          ("11-control-centre", b11), ("12-when-things-go-wrong", b12), ("13-mockups", b13), ("14-credits", b14)]
