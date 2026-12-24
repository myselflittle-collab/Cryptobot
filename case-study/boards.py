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
    big = candle_chart(BTC_4H, 1500, 760, 120, last=47189.33, fs=24)
    return board(1, "Control in volatility", f'''
<div style="position:absolute;left:128px;top:220px;width:1200px">
  <div style="display:flex;align-items:center;gap:26px">{LOGO(96)}<span style="font:600 64px Plex;letter-spacing:-.02em">CryptoBot</span></div>
  <div class="h1" style="margin-top:110px;font-size:136px">Automate execution.<br><span class="bl">Keep control.</span></div>
  <p class="lead" style="margin-top:44px;width:1060px">Brand identity, product and interface design for an automated spot-trading app built for a bear market: bots that explain every order and stop when you say so.</p>
  <div style="display:flex;gap:16px;margin-top:56px"><span class="tag">Self-initiated concept</span><span class="tag">Grid · DCA · Signal bots</span><span class="tag">Paper trading first</span></div>
</div>
<div class="panel" style="position:absolute;left:1380px;top:250px;width:1180px;height:1220px;padding:56px;overflow:hidden">
  <div class="row"><div><div class="kick" style="color:{C['mute']}">BTC / USDT · 4H</div><div class="m" style="font:600 96px PlexMono;letter-spacing:-.04em;margin-top:14px">47,189.33</div>
  <div style="display:flex;gap:28px;font:500 34px PlexMono;margin-top:6px"><span class="up">+4.06% 24h</span><span class="dn">−22.95% 30d</span></div></div></div>
  <div style="margin:60px -10px 0">{candle_chart(BTC_4H, 1080, 720, 110, last=47189.33, fs=22)}</div>
</div>
{phone("S18-bot-control", 2380, 330, 560, 0, 3)}''')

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
    return board(5, "Read the market", f'''
<div style="position:absolute;left:128px;top:220px;width:760px">
  <div class="kick">Markets</div>
  <div class="h2" style="margin-top:24px">Price, depth and flow on one thumb.</div>
  <p class="lead" style="margin-top:30px">Watchlist, a real candlestick chart with EMA 9/21 and volume, and an order book ordered correctly around a one-cent spread.</p>
</div>
{phone("S04-markets", 128, 700, 400)}
<div class="panel" style="position:absolute;left:960px;top:220px;width:1250px;height:1360px;padding:48px">
  <div class="row"><div><div class="kick" style="color:{C['mute']}">BTC / USDT · 1H · last 48 hours</div><div class="m" style="font:600 76px PlexMono;letter-spacing:-.03em;margin-top:10px">47,189.33 <span class="up" style="font-size:40px">+4.06%</span></div></div>
  <div style="display:flex;gap:14px"><span class="tag" style="color:{C['amber']}">EMA 9</span><span class="tag bl">EMA 21</span></div></div>
  <div style="margin-top:50px">{candle_chart(BTC_1H, 1150, 1000, 170, last=47189.33, fs=22)}</div>
</div>
{phone("S06-order-book", 2290, 250, 560)}
{callout(1, 2290, 1520, "Spread 0.01", "Asks above, bids below, depth bars to scale.", 700)}''')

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
    W, H = 760, 520
    # grid diagram
    import math
    gl = "".join(f'<line x1="0" x2="{W}" y1="{40+i*44}" y2="{40+i*44}" stroke="{C["blue"]}" stroke-opacity=".35"/>' for i in range(10))
    path = "M0 260 " + " ".join(f"L{x} {260+math.sin(x/38)*150}" for x in range(0, W+1, 8))
    dots = "".join(f'<circle cx="{x}" cy="{260+math.sin(x/38)*150:.0f}" r="9" fill="{C["teal"] if math.cos(x/38)<0 else C["red"]}"/>' for x in range(30, W, 60))
    g = f'<svg width="{W}" height="{H}">{gl}<path d="{path}" fill="none" stroke="{C["ice"]}" stroke-width="4"/>{dots}</svg>'
    # dca diagram
    pts = [(0, 80), (150, 170), (300, 250), (450, 330), (600, 260), (760, 150)]
    d = "M" + " L".join(f"{x} {y}" for x, y in pts)
    buys = "".join(f'<circle cx="{x}" cy="{y}" r="{10+i*4}" fill="{C["teal"]}" fill-opacity=".85"/>' for i, (x, y) in enumerate(pts[:4]))
    dca = f'<svg width="{W}" height="{H}"><path d="{d}" fill="none" stroke="{C["ice"]}" stroke-width="4"/>{buys}<line x1="0" x2="{W}" y1="225" y2="225" stroke="{C["amber"]}" stroke-dasharray="10 8" stroke-width="3"/><text x="10" y="212" fill="{C["amber"]}" font-family="PlexMono" font-size="26">average entry</text><line x1="0" x2="{W}" y1="185" y2="185" stroke="{C["blue"]}" stroke-width="3"/><text x="430" y="172" fill="{C["blue"]}" font-family="PlexMono" font-size="26">take profit +1.8%</text></svg>'
    # signal diagram
    sp = "M0 200 " + " ".join(f"L{x} {200+math.sin(x/60)*90+math.sin(x/17)*14}" for x in range(0, W+1, 8))
    rsi = "M0 470 " + " ".join(f"L{x} {420+math.sin(x/60-1.2)*70}" for x in range(0, W+1, 8))
    sig = f'<svg width="{W}" height="{H}"><path d="{sp}" fill="none" stroke="{C["ice"]}" stroke-width="4"/><line x1="0" x2="{W}" y1="460" y2="460" stroke="{C["red"]}" stroke-dasharray="8 8" stroke-width="2"/><path d="{rsi}" fill="none" stroke="{C["amber"]}" stroke-width="3"/><circle cx="285" cy="282" r="14" fill="{C["teal"]}"/><line x1="285" x2="285" y1="300" y2="480" stroke="{C["teal"]}" stroke-dasharray="6 6" stroke-width="2"/><text x="20" y="60" fill="{C["teal"]}" font-family="PlexMono" font-size="26">● entry: RSI &lt; 30 + EMA cross</text><line x1="230" x2="560" y1="330" y2="330" stroke="{C["red"]}" stroke-width="2"/><text x="420" y="360" fill="{C["red"]}" font-family="PlexMono" font-size="24">stop −4%</text></svg>'
    def col(icn, name, how, wins, loses, svg, colr):
        return f'''<div class="panel" style="padding:52px;display:flex;flex-direction:column;gap:30px">
        <div style="display:flex;gap:22px;align-items:center"><div style="width:96px;height:96px;border-radius:24px;background:{colr}22;display:grid;place-items:center">{ic(icn,52,colr)}</div><div style="font:600 60px Plex">{name}</div></div>
        <div style="height:{H}px;border-radius:20px;background:{C['bg']};overflow:hidden">{svg}</div>
        <p class="ann">{how}</p>
        <div class="ann" style="display:flex;gap:16px">{ic('check',36,C['teal'])}<span><b>Wins:</b> {wins}</span></div>
        <div class="ann" style="display:flex;gap:16px">{ic('alert',36,C['red'])}<span><b>Loses:</b> {loses}</span></div></div>'''
    return board(7, "Three engines, different logic", f'''
<div class="kick" style="margin-top:80px">Strategies</div>
<div class="h2" style="margin-top:20px">Three engines. Each one says how it can lose.</div>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:48px;margin-top:70px">
  {col('grid','Grid','Buy and sell orders on fixed levels; each bounce between two lines books a small profit.','sideways, choppy ranges','price leaves the range and keeps falling',g,C['blue'])}
  {col('dca','DCA','Buys more as price falls, lowering the average, then sells the whole position at one target.','slow declines that recover','deep falls with no rebound; capital runs out',dca,C['teal'])}
  {col('signal','Signal','Trades only when your rules fire, with a stop and a target on every position.','clear, rule-based setups','false signals, gaps and stop slippage',sig,C['amber'])}
</div>''')

# 08 build your own bot
def b08():
    return board(8, "Build your own bot", f'''
<div style="position:absolute;left:128px;top:220px;width:760px">
  <div class="kick">Bot builder</div>
  <div class="h2" style="margin-top:24px">Different engines, different questions.</div>
  <p class="lead" style="margin-top:30px">Each strategy asks only for the parameters it needs, and translates them into money: profit per grid after fees, capital a DCA ladder can use, slippage on a stop.</p>
</div>
{phone("S10-strategy", 128, 790, 360)}
{phone("S11-grid-config", 1000, 220, 540)}
{phone("S12-dca-config", 1680, 300, 540)}
{phone("S13-signal-config", 2360, 220, 540)}
''')

# 09 risk before execution
def b09():
    return board(9, "Risk before execution", f'''
{phone("S14-risk-limits", 128, 230, 580, -2)}
{phone("S17-launch-review", 860, 300, 580, 2)}
<div style="position:absolute;left:1640px;top:230px;width:1430px">
  <div class="kick">Safety</div>
  <div class="h2" style="margin-top:24px">No bot launches until you have decided how it stops.</div>
  <p class="lead" style="margin-top:30px">Capital caps, a loss stop, a profit target and a daily limit across every bot. Limits run server-side, so they still fire when your phone is off.</p>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:40px;margin-top:70px">
    {callout(1, 0, 0, "Capital cap", "No single bot may use more than 60% of free balance.", 640, True)}
    {callout(2, 0, 0, "Hold to launch", "Live launches need a 1.5 s hold and two plain-language confirmations.", 640, True)}
    {callout(3, 0, 0, "Stops are not guarantees", "A triggered stop is a market order; the app says it may fill lower.", 640, True)}
    {callout(4, 0, 0, "Trade-only keys", "Keys that allow withdrawals are refused at connection.", 640, True)}
  </div>
</div>''')

# 10 backtest
def b10():
    return board(10, "Test before you trade", f'''
<div style="position:absolute;left:128px;top:220px;width:900px">
  <div class="kick">Backtesting</div>
  <div class="h2" style="margin-top:24px">A backtest that admits it lost.</div>
  <p class="lead" style="margin-top:30px">$1,000 on the BTC grid from 1 Oct to 22 Dec 2026 ends at $968 after $8 of fees and slippage. Holding BTC ended at $770.50. Both numbers are shown, side by side.</p>
</div>
<div class="panel" style="position:absolute;left:128px;top:900px;width:1460px;height:720px;padding:48px">
  <div class="row"><div><div class="lab" style="font-size:24px">Grid bot</div><div class="m" style="font:600 70px PlexMono">$968.00 <span class="dn" style="font-size:36px">−3.20%</span></div></div><div style="text-align:right"><div class="lab" style="font-size:24px">Buy &amp; hold BTC</div><div class="m mu" style="font:600 70px PlexMono">$770.50 <span class="dn" style="font-size:36px">−22.95%</span></div></div></div>
  <div style="margin-top:40px">{line_chart([BT_BOT, BT_HODL], 1360, 420, [C['blue'], C['dim']], dash=[None, '10 10'], zero=1000)}</div>
</div>
{phone("S15-backtest-setup", 1720, 230, 560)}
{phone("S16-backtest-results", 2400, 300, 560)}''')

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
<div style="position:absolute;left:128px;top:220px;width:2900px;display:flex;justify-content:space-between;align-items:flex-end">
  <div><div class="kick">States &amp; incidents</div><div class="h2" style="margin-top:24px;width:1500px">Designed for the bad day, not the demo.</div></div>
  <p class="lead" style="width:1150px">Connection loss, stale prices, rejected orders, an empty first run in paper mode and a single emergency stop that cancels every order.</p>
</div>
{phone("S19-alerts", 128, 640, 470)}
{phone("S23-connection-lost", 740, 640, 470)}
{phone("S22-empty-paper", 1352, 640, 470)}
{phone("S24-emergency-stop", 1964, 640, 470)}
<div style="position:absolute;left:2580px;top:660px;width:490px;display:flex;flex-direction:column;gap:46px">
  {callout(1,0,0,"API timeout","Bots pause in 3 failed calls; orders stay put.",490,True)}
  {callout(2,0,0,"Stale price","Entries are skipped when a feed is older than 20 s.",490,True)}
  {callout(3,0,0,"Paper first","An empty state that teaches instead of selling.",490,True)}
  {callout(4,0,0,"Kill switch","Pauses bots, cancels 41 orders, sells nothing.",490,True)}
</div>''')

# 13 mockups
def b13():
    return board(13, "Precision in your pocket", f'''
<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 70% 40%,#16243a 0%,{C['bg']} 60%)"></div>
<div style="position:absolute;left:128px;top:220px;width:900px">
  <div class="kick">In use</div>
  <div class="h2" style="margin-top:24px">Built for the 7 a.m. check.</div>
  <p class="lead" style="margin-top:30px">Price, bots and risk in under ten seconds, before the market moves again.</p>
  <div style="display:flex;gap:16px;margin-top:50px;flex-wrap:wrap"><span class="tag">24 screens</span><span class="tag">3 strategies</span><span class="tag">8 incident states</span></div>
</div>
<div style="position:absolute;left:1080px;top:330px;transform:rotate(-14deg) scale(.9);transform-origin:left top">
  {phone("S05-pair-chart", 0, 140, 520).replace('position:absolute;','position:absolute;')}
  {phone("S03-portfolio", 600, 40, 560)}
  {phone("S09-my-bots", 1240, 120, 520)}
  {phone("S16-backtest-results", 1860, 20, 520)}
</div>''')

# 14 closing
def b14():
    return board(14, "Automation without illusion", f'''
<div style="position:absolute;left:128px;top:240px;width:1700px">
  <div style="display:flex;align-items:center;gap:26px">{LOGO(96)}<span style="font:600 64px Plex;letter-spacing:-.02em">CryptoBot</span></div>
  <div class="h1" style="margin-top:90px">A bot should make you calmer, not richer overnight.</div>
  <p class="lead" style="margin-top:40px;width:1500px">CryptoBot is a self-initiated concept. It is not a real product, not financial advice and does not trade.</p>
</div>
<div class="panel" style="position:absolute;right:128px;top:240px;width:1040px;padding:56px">
  <div class="lab" style="font-size:24px">Market data disclosure</div>
  <p class="ann" style="margin-top:18px">Spot prices are a public snapshot of 23 Dec 2026, 07:00 ET: BTC $47,189.33, ETH $1,518.09, XRP $0.76, USDT $1.00 (Fortune) and SOL about $58 (CoinMarketCap). Candles, order book, balances, bot results and backtests are simulated, but reconcile with those prices.</p>
  <div class="lab" style="font-size:24px;margin-top:44px">Scope</div>
  <p class="ann" style="margin-top:18px">Brand identity · product strategy · 24 iOS screens · data visualisation · Behance presentation</p>
  <div class="lab" style="font-size:24px;margin-top:44px">Type &amp; tools</div>
  <p class="ann" style="margin-top:18px">IBM Plex Sans and IBM Plex Mono (SIL OFL) · hand-built SVG charts</p>
</div>
<div style="position:absolute;left:128px;bottom:170px;font:600 52px Plex">Concept &amp; art direction: Purnananda Mishra</div>
<div style="position:absolute;left:1500px;top:1000px;display:flex;gap:28px">{"".join(f'<img src="out/screens/{n}.png" width="250" style="border-radius:28px;border:1px solid {C["line"]}">' for n in ["S01-welcome","S05-pair-chart","S11-grid-config","S16-backtest-results","S20-account"])}</div>''')

BOARDS = [("01-cover", b01), ("02-trading-without-guesswork", b02), ("03-identity", b03), ("04-portfolio", b04), ("05-read-the-market", b05),
          ("06-positions", b06), ("07-three-engines", b07), ("08-build-a-bot", b08), ("09-risk", b09), ("10-backtest", b10),
          ("11-control-centre", b11), ("12-when-things-go-wrong", b12), ("13-mockups", b13), ("14-credits", b14)]
