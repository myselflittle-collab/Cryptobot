import { useMemo, useState } from 'react'

// All numbers are made-up sample data for a UI concept. Nothing here trades.
const COINS = [
  { sym: 'BTC', name: 'Bitcoin', qty: 0.042, price: 8125000, ch: 2.4, color: '#F7931A' },
  { sym: 'ETH', name: 'Ethereum', qty: 0.65, price: 305000, ch: -1.1, color: '#8C8CF7' },
  { sym: 'SOL', name: 'Solana', qty: 4.2, price: 15800, ch: 5.8, color: '#2EE6A6' },
  { sym: 'USDT', name: 'Tether', qty: 120, price: 86, ch: 0, color: '#26A17B' },
]
const BOTS0 = [
  { id: 1, name: 'BTC Grid Bot', pair: 'BTC/USDT', strat: 'Grid', pnl: 6.2, on: true },
  { id: 2, name: 'ETH DCA Bot', pair: 'ETH/USDT', strat: 'DCA', pnl: 3.1, on: true },
  { id: 3, name: 'SOL Momentum', pair: 'SOL/USDT', strat: 'Momentum', pnl: -1.4, on: false },
]
const SERIES = {
  '1D': [40, 42, 41, 45, 44, 47, 46, 50, 49, 52, 51, 55],
  '1W': [30, 34, 33, 38, 36, 42, 40, 44, 48, 46, 52, 55],
  '1M': [20, 26, 24, 31, 35, 33, 40, 38, 45, 49, 47, 55],
}
const inr = (n) => '₹' + Math.round(n).toLocaleString('en-IN')
const SCREENS = [['home', 'Portfolio'], ['bots', 'Bots'], ['new', 'New bot'], ['alerts', 'Alerts']]
const ICONS = {
  home: 'M3 3v18h18M7 15l4-4 3 3 6-6',
  bots: 'M8 8h8v8H8zM12 3v3M12 18v3M3 12h3M18 12h3',
  new: 'M12 5v14M5 12h14',
  alerts: 'M18 8a6 6 0 0 0-12 0c0 7-3 9-3 9h18s-3-2-3-9M13.7 21a2 2 0 0 1-3.4 0',
}

function Icon({ d }) {
  return <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true"><path d={d} /></svg>
}

function Chart({ data }) {
  const w = 300, h = 120
  const min = Math.min(...data), max = Math.max(...data)
  const pts = data.map((v, i) => [(i / (data.length - 1)) * w, h - ((v - min) / (max - min || 1)) * (h - 16) - 8])
  const line = pts.map((p, i) => (i ? 'L' : 'M') + p[0].toFixed(1) + ' ' + p[1].toFixed(1)).join(' ')
  return (
    <svg viewBox={`0 0 ${w} ${h}`} width="100%" height={h} aria-label="Portfolio value trend (sample data)">
      <defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#2EE6A6" stopOpacity=".35" /><stop offset="1" stopColor="#2EE6A6" stopOpacity="0" /></linearGradient></defs>
      <path d={line + ` L${w} ${h} L0 ${h}Z`} fill="url(#g)" />
      <path d={line} fill="none" stroke="#2EE6A6" strokeWidth="2.5" strokeLinejoin="round" />
    </svg>
  )
}

export default function App() {
  const [screen, setScreen] = useState('home')
  const [range, setRange] = useState('1W')
  const [bots, setBots] = useState(BOTS0)
  const [form, setForm] = useState({ pair: 'BTC/USDT', strat: 'Grid', amount: 5000, risk: 'Medium' })
  const [made, setMade] = useState(false)
  const total = useMemo(() => COINS.reduce((a, c) => a + c.qty * c.price, 0), [])
  const toggle = (id) => setBots((b) => b.map((x) => (x.id === id ? { ...x, on: !x.on } : x)))
  const create = () => {
    setBots((b) => [...b, { id: Date.now(), name: form.pair.split('/')[0] + ' ' + form.strat + ' Bot', pair: form.pair, strat: form.strat, pnl: 0, on: true }])
    setMade(true)
  }

  return (
    <div className="stage">
      <section className="copy">
        <div className="logo"><span className="dot" />CryptoBot</div>
        <h1>Automate your crypto strategy, calmly.</h1>
        <p>CryptoBot lets you set up grid, DCA and momentum bots, watch your portfolio and get alerts, all from one clean dashboard. This is a UI/UX concept with sample numbers, not a real trading app.</p>
        <div className="chips">{SCREENS.map(([k, l]) => <button key={k} className={'chip' + (screen === k ? ' on' : '')} onClick={() => setScreen(k)}>{l}</button>)}</div>
        <p className="credit">Concept & art direction: Purnananda Mishra · fictional product · not financial advice</p>
      </section>

      <section className="phone" aria-label="CryptoBot app preview">
        <div className="notch" />
        <div className="screen">
          {screen === 'home' && (
            <div className="pad">
              <small className="muted">Total balance</small>
              <div className="bal">{inr(total)}</div>
              <div className="up">+₹4,210 (+0.9%) today</div>
              <div className="ranges">{Object.keys(SERIES).map((r) => <button key={r} className={r === range ? 'on' : ''} onClick={() => setRange(r)}>{r}</button>)}</div>
              <Chart data={SERIES[range]} />
              <h3>Holdings</h3>
              <ul className="list">
                {COINS.map((c) => (
                  <li key={c.sym}>
                    <span className="coin" style={{ background: c.color }}>{c.sym[0]}</span>
                    <div className="grow"><b>{c.name}</b><small>{c.qty} {c.sym}</small></div>
                    <div className="right"><b>{inr(c.qty * c.price)}</b><small className={c.ch > 0 ? 'pos' : c.ch < 0 ? 'neg' : ''}>{c.ch > 0 ? '+' : ''}{c.ch}%</small></div>
                  </li>
                ))}
              </ul>
            </div>
          )}

          {screen === 'bots' && (
            <div className="pad">
              <h2>Your bots</h2>
              <p className="muted">{bots.filter((b) => b.on).length} running · {bots.length} total</p>
              <ul className="list">
                {bots.map((b) => (
                  <li key={b.id} className="bot">
                    <div className="grow"><b>{b.name}</b><small>{b.pair} · {b.strat}</small></div>
                    <small className={b.pnl > 0 ? 'pos' : b.pnl < 0 ? 'neg' : ''}>{b.pnl > 0 ? '+' : ''}{b.pnl}%</small>
                    <button role="switch" aria-checked={b.on} aria-label={'Run ' + b.name} className={'switch' + (b.on ? ' on' : '')} onClick={() => toggle(b.id)}><span /></button>
                  </li>
                ))}
              </ul>
              <button className="btn wide" onClick={() => { setMade(false); setScreen('new') }}>+ Create a bot</button>
            </div>
          )}

          {screen === 'new' && (
            <div className="pad">
              <h2>New bot</h2>
              <label className="field">Trading pair
                <select value={form.pair} onChange={(e) => setForm({ ...form, pair: e.target.value })}>{['BTC/USDT', 'ETH/USDT', 'SOL/USDT'].map((p) => <option key={p}>{p}</option>)}</select>
              </label>
              <div className="field">Strategy
                <div className="seg">{['Grid', 'DCA', 'Momentum'].map((s) => <button key={s} className={form.strat === s ? 'on' : ''} onClick={() => setForm({ ...form, strat: s })}>{s}</button>)}</div>
              </div>
              <label className="field">Investment: {inr(form.amount)}
                <input type="range" min="1000" max="50000" step="500" value={form.amount} onChange={(e) => setForm({ ...form, amount: +e.target.value })} />
              </label>
              <div className="field">Risk level
                <div className="seg">{['Low', 'Medium', 'High'].map((s) => <button key={s} className={form.risk === s ? 'on' : ''} onClick={() => setForm({ ...form, risk: s })}>{s}</button>)}</div>
              </div>
              <div className="note">Preview only. In this concept, bots don't place real orders.</div>
              <button className="btn wide" onClick={create}>{made ? 'Bot created ✓' : 'Create bot'}</button>
              {made && <button className="btn ghost wide" onClick={() => setScreen('bots')}>See it in Bots</button>}
            </div>
          )}

          {screen === 'alerts' && (
            <div className="pad">
              <h2>Alerts</h2>
              <ul className="list">
                {[['BTC Grid Bot', 'Sold 0.002 BTC at the upper grid', '2m'], ['Price alert', 'SOL crossed ₹15,500', '18m'], ['ETH DCA Bot', 'Bought ₹1,000 of ETH', '1h'], ['Weekly report', 'Your bots made +2.8% this week', '1d']].map(([t, s, w]) => (
                  <li key={t + w}><span className="ping" /><div className="grow"><b>{t}</b><small>{s}</small></div><small className="muted">{w}</small></li>
                ))}
              </ul>
            </div>
          )}
        </div>
        <nav className="tabbar">{SCREENS.map(([k, l]) => <button key={k} className={screen === k ? 'on' : ''} onClick={() => setScreen(k)}><Icon d={ICONS[k]} /><span>{l}</span></button>)}</nav>
      </section>
    </div>
  )
}
