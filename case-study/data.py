"""CryptoBot sample data.

Spot prices are the published snapshot for 23 Dec 2026, 7:00 a.m. ET (BTC, ETH, XRP, USDT: Fortune;
SOL ~ $58: CoinMarketCap via cryptoticker, Dec 2026). Everything else (candles, order book, balances,
bot results, backtests) is simulated sample data that is built to reconcile with those prices.
"""
import math, random

SNAP = "23 Dec 2026 · 07:00 ET"
PRICES = {
    "BTC": dict(name="Bitcoin", px=47189.33, d24=4.06, d30=-22.95, hi=47612.40, lo=45210.15, vol="31.8B"),
    "ETH": dict(name="Ethereum", px=1518.09, d24=2.84, d30=-26.10, hi=1531.70, lo=1462.30, vol="11.2B"),
    "SOL": dict(name="Solana", px=58.20, d24=5.12, d30=-29.40, hi=59.10, lo=54.85, vol="2.06B"),
    "XRP": dict(name="XRP", px=0.7612, d24=1.94, d30=-31.80, hi=0.7690, lo=0.7385, vol="1.41B"),
    "USDT": dict(name="Tether", px=1.00, d24=0.00, d30=0.00, hi=1.00, lo=0.99, vol="48.6B"),
}
COIN = {  # glyph colour, glyph text
    "BTC": ("#F7931A", "B"), "ETH": ("#627EEA", "E"), "SOL": ("#9B6BFF", "S"),
    "XRP": ("#9AA4B2", "X"), "USDT": ("#26A17B", "T"),
}

# ---- portfolio (live account) ---------------------------------------------------------------
HOLD = [("USDT", 7912.40), ("BTC", 0.1450), ("ETH", 1.80), ("SOL", 16.0)]
def value(sym, qty): return qty * PRICES[sym]["px"]
EQUITY = round(sum(value(s, q) for s, q in HOLD), 2)            # 18,418.61
PNL30 = -1382.74
PNL30_PCT = round(PNL30 / (EQUITY - PNL30) * 100, 2)            # -6.98 %
IN_BOTS = 9500.00                                               # 5,000 grid + 3,000 dca + 1,500 signal
FREE_USDT = 7912.40 - 0                                         # free cash kept outside bots

# ---- BTC 1H candles: 48 hours ending at the snapshot price -----------------------------------
def candles(n=48, end=47189.33, start=46140.0, seed=7, vol=0.0042):
    rnd = random.Random(seed)
    path = [start]
    for i in range(1, n):
        drift = (end - start) / n
        # dip in the middle, recovery late: the 24h +4% bounce
        shape = -260 * math.sin(i / n * math.pi * 1.25)
        path.append(start + drift * i + shape + rnd.gauss(0, start * vol))
    path[-1] = end
    out, prev = [], path[0] * (1 - 0.002)
    for c in path:
        o = prev; cl = c
        hi = max(o, cl) * (1 + abs(rnd.gauss(0, 0.0018)))
        lo = min(o, cl) * (1 - abs(rnd.gauss(0, 0.0018)))
        v = abs(rnd.gauss(820, 260)) + abs(cl - o) * 0.9
        out.append(dict(o=o, h=hi, l=lo, c=cl, v=v)); prev = cl
    return out
BTC_1H = candles()
# BTC 4H candles for 10 days: falls from 50.5k into the 44k area, then the 24h bounce to the snapshot
def candles4h(n=60, seed=21):
    rnd = random.Random(seed); pts = []
    for i in range(n):
        t = i / (n - 1)
        base = 50500 - 6300 * min(1, t / 0.72) ** 1.2 + max(0, t - 0.72) / 0.28 * 2950
        pts.append(base + rnd.gauss(0, 420) + math.sin(i / 2.3) * 300)
    pts[-1] = 47189.33
    out, prev = [], pts[0] + 300
    for cl in pts:
        o = prev; hi = max(o, cl) + abs(rnd.gauss(0, 160)); lo = min(o, cl) - abs(rnd.gauss(0, 160))
        out.append(dict(o=o, h=hi, l=lo, c=cl, v=abs(rnd.gauss(900, 300)) + abs(cl - o) * 0.4)); prev = cl
    return out
BTC_4H = candles4h()

# BTC daily closes for 30 days (61,246 -> 47,189) for the dashboard line
def daily(n=31, a=61246.24, b=47189.33, seed=3):
    rnd = random.Random(seed); pts = []
    for i in range(n):
        t = i / (n - 1)
        pts.append(a + (b - a) * (t ** 0.8) + math.sin(t * 9) * 900 + rnd.gauss(0, 700))
    pts[0], pts[-1] = a, b
    pts[-2] = 45347.89
    return pts
BTC_30D = daily()
# account equity over 30 days (falls far less than BTC because ~43% is in USDT and bots)
EQ_30D = [ (EQUITY - PNL30) + (EQUITY - (EQUITY - PNL30)) * (i / 30) ** 0.9 + math.sin(i / 3) * 70 for i in range(31)]
EQ_30D[-1] = EQUITY

# ---- order book around the price -----------------------------------------------------------
def book(px=47189.33, rows=9, seed=11):
    rnd = random.Random(seed); asks, bids = [], []
    a, b = px + 0.01, px
    for i in range(rows):
        asks.append((a, round(abs(rnd.gauss(0.42, 0.35)) + 0.012, 4))); a += round(rnd.uniform(0.8, 6.5), 2)
        bids.append((b, round(abs(rnd.gauss(0.45, 0.35)) + 0.011, 4))); b -= round(rnd.uniform(0.8, 6.5), 2)
    return asks, bids
ASKS, BIDS = book()

TRADES = [("47,189.33", "0.0124", "buy", "07:04:51"), ("47,189.32", "0.2810", "sell", "07:04:49"),
          ("47,190.05", "0.0031", "buy", "07:04:47"), ("47,188.40", "0.0560", "sell", "07:04:44"),
          ("47,188.41", "0.1102", "buy", "07:04:40"), ("47,186.90", "0.0042", "sell", "07:04:38")]

# ---- bots ----------------------------------------------------------------------------------
GRID = dict(pair="BTC/USDT", lo=43000, hi=51000, grids=40, invest=5000.00, step_pct="0.46–0.50",
            runtime="6d 14h", trades=58, grid_profit=86.40, unreal=-212.30, fees=7.92)
GRID["total"] = round(GRID["grid_profit"] + GRID["unreal"], 2)              # -125.90
DCA = dict(pair="ETH/USDT", base=100, safety=5, step=2.5, scale=1.4, tp=1.8, invest=3000.00,
           filled=3, avg=1553.30, qty=0.2807, runtime="11d 2h", cycles=4, closed_profit=41.28)
DCA["unreal"] = round((PRICES["ETH"]["px"] - DCA["avg"]) * DCA["qty"], 2)    # -19.92
SIG = dict(pair="SOL/USDT", rule="RSI(14) < 30 and EMA 9 crosses above EMA 21", invest=1500.00,
           mode="Paper", signals=7, taken=4, profit=-18.60)

# backtest: grid on BTC, 1 Oct – 22 Dec 2026, $1,000
BT = dict(start=1000.00, end=968.00, fees=8.00, slip="0.05% per fill", trades=212, max_dd=-11.40,
          bench_end=770.50, period="1 Oct – 22 Dec 2026")
def bt_curves(seed=5):
    rnd = random.Random(seed); a, b, A, B = 1000, 1000, [], []
    for i in range(83):
        t = i / 82
        b = 1000 + (770.5 - 1000) * (t ** 1.1) + math.sin(t * 14) * 28 + rnd.gauss(0, 9)
        a = 1000 + (968 - 1000) * t + math.sin(t * 11) * 22 - (55 * math.sin(t * math.pi) ** 6) + rnd.gauss(0, 4)
        A.append(a); B.append(b)
    A[0] = B[0] = 1000; A[-1], B[-1] = 968, 770.5
    return A, B
BT_BOT, BT_HODL = bt_curves()

def usd(x, d=2, sign=False):
    s = f"{abs(x):,.{d}f}"
    if sign: return ("+" if x >= 0 else "−") + "$" + s
    return ("−$" if x < 0 else "$") + s
def pct(x, d=2): return ("+" if x >= 0 else "−") + f"{abs(x):.{d}f}%"
def num(x, d=2): return f"{x:,.{d}f}"
