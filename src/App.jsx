import { useEffect, useMemo, useRef, useState } from 'react'
import { ArrowLeft, Bell, Check, ChevronRight, MoreHorizontal, Plus, X } from 'lucide-react'
import { ALERTS, art, BACKTEST, BOTS, HOLDINGS, inr, lakh, pct, PERIODS, signed, STRATEGIES, TOTAL } from './data.js'
import { useReveal, reducedMotion } from './useReveal.js'

const TABS = [['portfolio', 'Portfolio'], ['bots', 'Bots'], ['create', 'Create bot'], ['alerts', 'Alerts']]
const APP_TABS = [['portfolio', 'Portfolio'], ['bots', 'Bots'], ['create', 'Create'], ['alerts', 'Alerts']]

/* ---------- symbol ---------- */
function Symbol({ size = 28 }) {
  return (
    <svg width={size} height={size} viewBox="0 0 32 32" aria-hidden="true">
      <rect x="1" y="1" width="30" height="30" rx="9" fill="#111316" />
      <circle cx="16" cy="16" r="8.5" fill="none" stroke="#3354E8" strokeWidth="2.4" />
      <path d="M16 16 L21.5 10.5" stroke="#F2F0EB" strokeWidth="2.2" strokeLinecap="round" />
      <circle cx="16" cy="16" r="2.2" fill="#F2F0EB" />
    </svg>
  )
}

/* ---------- chart ---------- */
const N = 64
function resample(v) {
  return Array.from({ length: N }, (_, i) => {
    const x = (i / (N - 1)) * (v.length - 1), a = Math.floor(x), b = Math.min(v.length - 1, a + 1)
    return v[a] + (v[b] - v[a]) * (x - a)
  })
}
function niceRange(vals, zero) {
  let lo = Math.min(...vals, zero ? 0 : Infinity), hi = Math.max(...vals, zero ? 0 : -Infinity)
  const pad = (hi - lo) * 0.12 || 1
  return [lo - pad, hi + pad]
}

function Chart({ values, labels, ticks, w = 326, h = 170, zero = false, yFmt, tipFmt, yTicks = 3, second, drawKey, onScrub, endDot }) {
  const [shown, setShown] = useState(() => resample(values))
  const [hover, setHover] = useState(null)
  const from = useRef(resample(values))
  const svgRef = useRef(null)
  const range = useMemo(() => niceRange(second ? [...values, ...second] : values, zero), [values, second, zero])
  const [rLo, rHi] = range
  // interpolate between datasets (400 ms)
  useEffect(() => {
    const target = resample(values), start = from.current, t0 = performance.now(), dur = reducedMotion() ? 0 : 380
    let raf
    const step = (t) => {
      const k = dur ? Math.min(1, (t - t0) / dur) : 1, e = 1 - Math.pow(1 - k, 3)
      const cur = target.map((v, i) => start[i] + (v - start[i]) * e)
      setShown(cur); from.current = cur
      if (k < 1) raf = requestAnimationFrame(step)
    }
    raf = requestAnimationFrame(step)
    return () => cancelAnimationFrame(raf)
  }, [values])

  const L = 46, R = 6, T = 8, B = 22, iw = w - L - R, ih = h - T - B
  const X = (i, n) => L + (i / (n - 1)) * iw
  const Y = (v) => T + ih - ((v - rLo) / (rHi - rLo)) * ih
  const path = (arr) => arr.map((v, i) => (i ? 'L' : 'M') + X(i, arr.length).toFixed(1) + ' ' + Y(v).toFixed(1)).join(' ')
  const line = path(shown)
  const area = line + ` L ${X(N - 1, N)} ${T + ih} L ${L} ${T + ih} Z`
  const yt = Array.from({ length: yTicks }, (_, i) => rLo + ((rHi - rLo) * (i + 0.5)) / yTicks)

  const move = (e) => {
    const r = svgRef.current.getBoundingClientRect()
    const x = ((e.clientX - r.left) / r.width) * w
    const i = Math.round(((x - L) / iw) * (values.length - 1))
    setHover(Math.max(0, Math.min(values.length - 1, i)))
  }
  const key = (e) => {
    if (e.key === 'ArrowRight') setHover((h) => Math.min(values.length - 1, (h ?? -1) + 1))
    if (e.key === 'ArrowLeft') setHover((h) => Math.max(0, (h ?? values.length) - 1))
  }
  const hv = hover != null ? values[hover] : null
  useEffect(() => { onScrub && onScrub(hover) }, [hover])
  return (
    <div className="chart">
      <svg ref={svgRef} viewBox={`0 0 ${w} ${h}`} width="100%" role="img" tabIndex={0}
        aria-label={`Chart from ${tipFmt(values[0])} to ${tipFmt(values[values.length - 1])}`}
        onPointerMove={move} onPointerLeave={() => setHover(null)} onKeyDown={key} onBlur={() => setHover(null)}>
        {yt.map((v) => (
          <g key={v}><line x1={L} x2={w - R} y1={Y(v)} y2={Y(v)} className="grid" /><text x={L - 6} y={Y(v) + 3.5} className="ax" textAnchor="end">{yFmt(v)}</text></g>
        ))}
        {zero && <line x1={L} x2={w - R} y1={Y(0)} y2={Y(0)} className="zero" />}
        {ticks.map((i) => <text key={i} x={X(i, values.length)} y={h - 5} className="ax" textAnchor={i === 0 ? 'start' : i === values.length - 1 ? 'end' : 'middle'}>{labels[i]}</text>)}
        {!second && <path d={area} className="area" />}
        {second && <path d={path(resample(second))} className="line2" />}
        <path d={line} className="line" key={drawKey} pathLength="1" />
        {endDot && hv == null && <circle cx={X(values.length - 1, values.length)} cy={Y(values[values.length - 1])} r="3" className="enddot" />}
        {hv != null && (<g>
          <line x1={X(hover, values.length)} x2={X(hover, values.length)} y1={T} y2={T + ih} className="cross" />
          <circle cx={X(hover, values.length)} cy={Y(hv)} r="4" className="dot" />
        </g>)}
      </svg>
      {hv != null && (
        <div className="tip" style={{ left: `${(X(hover, values.length) / w) * 100}%`, top: `${(Y(hv) / h) * 100}%` }}>
          <small>{labels[hover]}</small><b>{tipFmt(hv)}</b>
        </div>
      )}
    </div>
  )
}

/* ---------- count-up ---------- */
function useCountUp(target, run) {
  const [v, setV] = useState(run ? 600000 : target)
  useEffect(() => {
    if (!run || reducedMotion()) { setV(target); return }
    const t0 = performance.now() + 500, from = 600000
    let raf
    const step = (t) => { const k = Math.max(0, Math.min(1, (t - t0) / 750)); setV(Math.round(from + (target - from) * (1 - Math.pow(1 - k, 3)))); if (k < 1) raf = requestAnimationFrame(step) }
    raf = requestAnimationFrame(step)
    return () => cancelAnimationFrame(raf)
  }, [])
  return v
}

/* ---------- strategy mini-diagrams ---------- */
function Diagram({ type }) {
  if (type === 'Grid') return (
    <svg viewBox="0 0 120 60" className="diag" aria-hidden="true">{Array.from({ length: 7 }, (_, i) => <line key={i} x1="6" x2="114" y1={8 + i * 7.3} y2={8 + i * 7.3} className="d-g" />)}
      <path d="M6 40 L22 26 L36 44 L52 22 L68 37 L84 18 L100 33 L114 24" className="d-l" />{[[22, 26], [52, 22], [84, 18]].map(([x, y]) => <circle key={x} cx={x} cy={y} r="2.6" className="d-s" />)}{[[36, 44], [68, 37], [100, 33]].map(([x, y]) => <circle key={x} cx={x} cy={y} r="2.6" className="d-b" />)}</svg>)
  if (type === 'DCA') return (
    <svg viewBox="0 0 120 60" className="diag" aria-hidden="true"><path d="M6 30 C 24 14, 34 46, 52 28 S 84 12, 114 26" className="d-l" />{[14, 36, 58, 80, 102].map((x) => <g key={x}><line x1={x} x2={x} y1="48" y2="54" className="d-g2" /><rect x={x - 5} y="46" width="10" height="4" rx="2" className="d-bar" /></g>)}</svg>)
  return (
    <svg viewBox="0 0 120 60" className="diag" aria-hidden="true"><path d="M6 44 C 26 44, 30 40, 44 34 S 70 14, 90 14 S 108 22, 114 30" className="d-l" /><path d="M6 46 C 30 46, 40 40, 58 32 S 92 22, 114 26" className="d-l2" /><circle cx="50" cy="31" r="3" className="d-b" /><circle cx="104" cy="22" r="3" className="d-s" /></svg>)
}

export default function App() {
  const [screen, setScreen] = useState('portfolio')
  const [dir, setDir] = useState('tab')
  const [period, setPeriod] = useState('7D')
  const [scrub, setScrub] = useState(null)
  const [bots, setBots] = useState(BOTS)
  const [filter, setFilter] = useState('All')
  const [botId, setBotId] = useState('grid')
  const [sheet, setSheet] = useState(null)
  const [toast, setToast] = useState(null)
  const [alerts, setAlerts] = useState(ALERTS)
  const [aFilter, setAFilter] = useState('All')
  const [step, setStep] = useState(0)
  const [strategy, setStrategy] = useState('Grid')
  const [form, setForm] = useState({ name: 'My grid bot', alloc: '10000', lower: '7500000', upper: '8500000', levels: '12' })
  const [agree, setAgree] = useState(false)
  const [testing, setTesting] = useState(false)
  const [created, setCreated] = useState(false)
  const toastT = useRef(0)
  const stage = useRef(null)
  const balance = useCountUp(TOTAL, true)
  useReveal([])

  const go = (s, d = 'fwd') => { setDir(d); setScreen(s); setSheet(null); setToast(null) }
  const tabGo = (s) => { if (s === 'create') { setStep(0); setCreated(false); setAgree(false) } go(s, 'tab') }
  const say = (msg, action) => { setToast({ msg, action }); clearTimeout(toastT.current); toastT.current = setTimeout(() => setToast(null), 6000) }
  const holdToast = () => clearTimeout(toastT.current)
  const releaseToast = () => { clearTimeout(toastT.current); toastT.current = setTimeout(() => setToast(null), 2500) }

  const P = PERIODS[period]
  const curV = scrub != null ? P.values[scrub] : P.values[P.values.length - 1]
  const change = curV - P.values[0]
  const changePct = (change / P.values[0]) * 100
  const running = bots.filter((b) => b.running).length
  const bot = bots.find((b) => b.id === botId)
  const unread = alerts.filter((a) => a.unread).length
  const tabActive = screen === 'detail' ? 'bots' : screen

  const setRunning = (id, val) => setBots((bs) => bs.map((b) => (b.id === id ? { ...b, running: val } : b)))
  const toggleBot = (b) => {
    if (b.running) setSheet(b.id)
    else { setRunning(b.id, true); say(`${b.name} resumed.`) }
  }
  const confirmPause = () => {
    const b = bots.find((x) => x.id === sheet); setRunning(b.id, false); setSheet(null)
    say(`${b.name} paused.`, { label: 'Undo', fn: () => setRunning(b.id, true) })
  }

  const errs = {}
  if (!form.name.trim()) errs.name = 'Give your bot a name.'
  if (!(+form.alloc >= 1000)) errs.alloc = 'Use at least ₹1,000 of simulated capital.'
  if (strategy === 'Grid') {
    if (!(+form.upper > +form.lower)) errs.upper = 'Upper price must be greater than lower price.'
    if (!(+form.levels >= 2 && +form.levels <= 50)) errs.levels = 'Choose between 2 and 50 grid levels.'
  }
  const ok = Object.keys(errs).length === 0
  const toReview = () => { setStep(2); setTesting(true); setTimeout(() => setTesting(false), reducedMotion() ? 0 : 600) }

  const phoneTo = (s) => { tabGo(s); stage.current?.scrollIntoView({ behavior: reducedMotion() ? 'auto' : 'smooth', block: 'center' }) }

  // gentle parallax for the still life
  const [par, setPar] = useState({ x: 0, y: 0, r: 0 })
  useEffect(() => {
    if (reducedMotion()) return
    const mm = (e) => setPar((p) => ({ ...p, x: (e.clientX / window.innerWidth - 0.5) * 12, y: (e.clientY / window.innerHeight - 0.5) * 12 }))
    const sc = () => setPar((p) => ({ ...p, r: Math.min(4, window.scrollY / 120) }))
    window.addEventListener('pointermove', mm); window.addEventListener('scroll', sc, { passive: true })
    return () => { window.removeEventListener('pointermove', mm); window.removeEventListener('scroll', sc) }
  }, [])

  const shownBots = bots.filter((b) => filter === 'All' || (filter === 'Running' ? b.running : !b.running))
  const shownAlerts = alerts.filter((a) => aFilter === 'All' || (aFilter === 'Unread' ? a.unread : a.kind !== 'range'))

  return (
    <div className="page">
      <header className="top">
        <div className="wrap top-in">
          <a href="#" className="brand"><Symbol /> CryptoBot</a>
          <span className="tag">Interactive concept · Sample data</span>
        </div>
      </header>

      <section className="wrap hero">
        <div className="pitch">
          <h1><span className="ln"><span>Automation,</span></span><span className="ln"><span>in plain sight.</span></span></h1>
          <p className="lead">A transparent dashboard for exploring simulated crypto strategies, monitoring your portfolio and understanding how automated bots behave.</p>
          <div className="ptabs" role="tablist" aria-label="Prototype screens">
            {TABS.map(([k, l]) => <button key={k} role="tab" aria-selected={tabActive === k} className={tabActive === k ? 'on' : ''} onClick={() => tabGo(k)}>{l}</button>)}
          </div>
          <div className="still">
            <img src={art('still-life')} alt="A smoked cobalt glass token leaning against a machined aluminium instrument with a dial" style={{ transform: `translate3d(${par.x * .5}px, ${par.y * .5}px, 0) rotate(${-par.r}deg)` }} />
          </div>
          <p className="disc"><i /> Fictional product. No real trading. Not financial advice.</p>
        </div>

        <div className="stage" ref={stage}>
          <div className="device">
            <div className="screen">
              <div className="status"><span>9:41</span><span className="cam" /><span className="bars" /></div>
              <div className={'view ' + dir} key={screen + (screen === 'create' ? step : '') + (created ? 'c' : '')}>

                {screen === 'portfolio' && (<div className="scr">
                  <div className="ahead"><h2>Portfolio</h2><span className="sim">Simulation</span></div>
                  <small className="lbl">Total value</small>
                  <p className="big num" aria-live="off" aria-label={inr(curV)}>{inr(scrub != null ? curV : balance)}</p>
                  <p className={'chg num ' + (change >= 0 ? 'up' : 'down')}>{signed(change)} ({pct(changePct)}) <span>· {scrub != null ? P.labels[scrub] : 'Last ' + (period === '1D' ? '24 hours' : period.replace('D', ' days'))}</span></p>
                  <div className="seg" role="tablist">{Object.keys(PERIODS).map((p) => <button key={p} role="tab" aria-selected={period === p} className={period === p ? 'on' : ''} onClick={() => setPeriod(p)}>{p}</button>)}</div>
                  <Chart values={P.values} labels={P.labels} ticks={P.ticks} h={182} yFmt={lakh} tipFmt={inr} drawKey="pf" onScrub={setScrub} />
                  <div className="kpis">
                    <button onClick={() => go('bots', 'tab')}><small>Bot allocation</small><b className="num">{inr(110000)}</b><span>17.9% of portfolio</span></button>
                    <button onClick={() => go('bots', 'tab')}><small>Active bots</small><b className="num">{running} of 3</b><span>{3 - running} paused</span></button>
                  </div>
                  <div className="sec"><h3>Holdings</h3><small>By value</small></div>
                  <ul className="hold">{HOLDINGS.map((h, i) => (
                    <li key={h.sym} style={{ '--i': i }}><img src={art(h.token)} alt="" /><div><b>{h.sym}</b><small>{h.name}</small></div><div className="r"><b className="num">{inr(h.value)}</b><small className="num">{((h.value / TOTAL) * 100).toFixed(1)}%</small></div></li>
                  ))}</ul>
                  <p className="fine">Sample data · No connected exchange</p>
                </div>)}

                {screen === 'bots' && (<div className="scr">
                  <div className="ahead"><h2>Your bots</h2><span className="sim">Simulation</span></div>
                  <p className="muted">Manage your simulated strategies.</p>
                  <p className="summary num"><i className="run" /> {running} running · <i /> {3 - running} paused</p>
                  <div className="seg">{['All', 'Running', 'Paused'].map((f) => { const n = f === 'All' ? 3 : f === 'Running' ? running : 3 - running; return <button key={f} className={filter === f ? 'on' : ''} aria-pressed={filter === f} onClick={() => setFilter(f)}>{f} <em>{n}</em></button> })}</div>
                  <div className="botlist">{shownBots.map((b) => (
                    <article key={b.id} className="bot">
                      <button className="bot-main" onClick={() => { setBotId(b.id); go('detail') }} aria-label={`${b.name} details`}>
                        <div className="bt"><b>{b.name}</b><small>{b.kind}</small></div>
                        <div className="bm"><div><small>Allocated</small><span className="num">{inr(b.alloc)}</span></div><div><small>Simulated P&L · 7D</small><span className={'num ' + (b.pnl >= 0 ? 'up' : 'down')}>{signed(b.pnl)}</span></div></div>
                        <div className="bf"><span>{b.pair}</span><span className="vd">View details <ChevronRight size={14} /></span></div>
                      </button>
                      <label className="sw"><span className="st">{b.running ? 'Running' : 'Paused'}</span><input type="checkbox" role="switch" checked={b.running} onChange={() => toggleBot(b)} aria-label={`${b.running ? 'Pause' : 'Resume'} ${b.name}`} /><i /></label>
                    </article>))}</div>
                  <button className="btn wide" onClick={() => tabGo('create')}><Plus size={17} /> Create a bot</button>
                </div>)}

                {screen === 'detail' && (<div className="scr">
                  <div className="bar"><button className="icon" aria-label="Back" onClick={() => go('bots', 'back')}><ArrowLeft size={19} /></button><b>Bot details</b><button className="icon" aria-label="More options"><MoreHorizontal size={19} /></button></div>
                  <div className="dhead"><div><h2>{bot.name}</h2><small>{bot.pair} · <span className={bot.running ? 'live' : 'idle'}>{bot.running ? 'Running' : 'Paused'}</span></small></div>
                    <button className="btn sm ghost" onClick={() => toggleBot(bot)}>{bot.running ? 'Pause bot' : 'Resume bot'}</button></div>
                  <div className="panel">
                    <small className="lbl">Simulated performance · 7D</small>
                    <p className={'mid num ' + (bot.pnl >= 0 ? 'up' : 'down')}>{signed(bot.pnl)}</p>
                    <p className="muted num">{pct((bot.pnl / bot.alloc) * 100)} on {inr(bot.alloc)} allocated</p>
                    <Chart values={bot.pnlSeries} labels={['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']} ticks={[0, 3, 6]} zero h={150} yFmt={(v) => (v < 0 ? '−' : '') + '₹' + Math.abs(Math.round(v / 10) * 10)} tipFmt={signed} drawKey={bot.id} />
                    <div className="pair2"><div><small>Allocated capital</small><b className="num">{inr(bot.alloc)}</b></div><div><small>Current simulated value</small><b className="num">{inr(bot.alloc + bot.pnl)}</b></div></div>
                  </div>
                  <h3 className="h3">Strategy settings</h3>
                  <table className="kv"><tbody>{bot.settings.map(([k, v]) => <tr key={k}><th>{k}</th><td className="num">{v}</td></tr>)}</tbody></table>
                  {bot.type === 'Grid' && (<figure className="gridfig" aria-label="12 grid levels between ₹75,00,000 and ₹85,00,000">
                    <svg viewBox="0 0 320 96">{Array.from({ length: 12 }, (_, i) => <line key={i} x1="56" x2="314" y1={8 + i * 7.3} y2={8 + i * 7.3} className={i === 0 || i === 11 ? 'gb' : 'gl'} />)}
                      <text x="50" y="11" textAnchor="end" className="ax">₹85L</text><text x="50" y="91" textAnchor="end" className="ax">₹75L</text>
                      <path d="M56 60 L90 46 L120 64 L150 40 L184 52 L214 30 L246 44 L280 22 L314 36" className="gp" /></svg>
                    <figcaption>12 levels · equal ₹90,909 intervals</figcaption></figure>)}
                  <h3 className="h3">Recent simulated activity</h3>
                  <ul className="act">{bot.activity.map(([t, w]) => <li key={t + w}><i />{t}<span>{w}</span></li>)}</ul>
                  <button className="btn wide ghost" onClick={() => say('Editing is not part of this concept.')}>Edit strategy</button>
                </div>)}

                {screen === 'create' && !created && (<div className="scr">
                  <div className="bar">{step > 0 ? <button className="icon" aria-label="Back" onClick={() => { setDir('back'); setStep(step - 1) }}><ArrowLeft size={19} /></button> : <span className="sp" />}<span className="sim">Simulation</span><button className="icon" aria-label="Close" onClick={() => go('portfolio', 'back')}><X size={18} /></button></div>
                  <ol className="steps">{['Strategy', 'Settings', 'Review'].map((s, i) => <li key={s} className={i === step ? 'on' : i < step ? 'done' : ''}><span>{i < step ? <Check size={11} strokeWidth={3} /> : i + 1}</span>{s}</li>)}</ol>
                  {step === 0 && (<>
                    <h2>Choose a strategy</h2>
                    <div className="strats" role="radiogroup">{STRATEGIES.map((s) => (
                      <button key={s.id} role="radio" aria-checked={strategy === s.id} className={'strat' + (strategy === s.id ? ' on' : '')} onClick={() => { setStrategy(s.id); setForm((f) => ({ ...f, name: `My ${s.id.toLowerCase()} bot` })) }}>
                        <Diagram type={s.id} /><div><b>{s.id}</b><small>{s.desc}</small></div><span className="radio" />
                      </button>))}</div>
                    <button className="btn wide" onClick={() => { setDir('fwd'); setStep(1) }}>Continue</button>
                  </>)}
                  {step === 1 && (<>
                    <h2>Configure your bot</h2>
                    <p className="muted">Fictional demonstration inputs.</p>
                    {[['name', 'Bot name', 'text'], ['alloc', 'Simulated allocation (₹)', 'number'], ...(strategy === 'Grid' ? [['lower', 'Lower price (₹)', 'number'], ['upper', 'Upper price (₹)', 'number'], ['levels', 'Grid levels', 'number']] : strategy === 'DCA' ? [] : [])].map(([k, l, t]) => (
                      <label key={k} className={'field' + (errs[k] ? ' bad' : '')}><span>{l}</span><input type={t} inputMode={t === 'number' ? 'numeric' : undefined} value={form[k]} onChange={(e) => setForm((f) => ({ ...f, [k]: e.target.value }))} aria-invalid={!!errs[k]} />{errs[k] && <em role="alert">{errs[k]}</em>}</label>))}
                    {strategy !== 'Grid' && <p className="note">{strategy === 'DCA' ? 'Sample schedule: ₹2,000 daily at 09:00 for 20 purchases.' : 'Sample signal: 14-day moving-average cross.'}</p>}
                    <div className="risk"><b>Risk considerations</b><p>The simulated strategy can lose value. Price movement beyond the configured range may prevent grid orders from triggering.</p></div>
                    <button className="btn wide" disabled={!ok} onClick={toReview}>Preview simulation</button>
                  </>)}
                  {step === 2 && (<>
                    <h2>Review simulation</h2>
                    <p className="muted">Illustrative 30-day backtest · Synthetic market data</p>
                    {testing ? (<div className="skel"><i className="s1" /><i className="s2" /><i className="s3" /></div>) : (<div className="panel">
                      <small className="lbl">Hypothetical ending value</small>
                      <p className="mid num">{inr(9680)}</p>
                      <p className="chg num down">−₹320 (−3.20%)</p>
                      <Chart values={BACKTEST.bot} second={BACKTEST.hold} labels={Array.from({ length: 30 }, (_, i) => 'Day ' + (i + 1))} ticks={[0, 14, 29]} h={140} yFmt={(v) => '₹' + (v / 1000).toFixed(1) + 'K'} tipFmt={inr} drawKey="bt" />
                      <p className="legend"><i className="l1" /> Illustrative strategy <i className="l2" /> Illustrative hold baseline</p>
                    </div>)}
                    <table className="kv"><tbody><tr><th>Starting value</th><td className="num">₹10,000</td></tr><tr><th>Simulated return</th><td className="num down">−3.20%</td></tr></tbody></table>
                    <p className="about">This example uses synthetic prices. It is not a prediction of future performance. Real-world fees, slippage and execution may produce different results.</p>
                    <label className="agree"><input type="checkbox" checked={agree} onChange={(e) => setAgree(e.target.checked)} /><i><Check size={12} strokeWidth={3} /></i>I understand this is a simulated bot and no real orders will be placed.</label>
                    <button className="btn wide" disabled={!agree || testing} onClick={() => { setDir('fwd'); setCreated(true) }}>Create simulated bot</button>
                  </>)}
                </div>)}

                {screen === 'create' && created && (<div className="scr center">
                  <svg className="okmark" viewBox="0 0 80 80" aria-hidden="true"><circle cx="40" cy="40" r="36" /><path d="M24 41 L35 52 L57 29" /></svg>
                  <h2>Your simulation is ready</h2>
                  <p className="muted">{form.name || 'Your bot'} has been created. No real funds have been used.</p>
                  <button className="btn wide" onClick={() => { setBotId('grid'); go('detail') }}>View bot</button>
                  <button className="btn wide ghost" onClick={() => go('portfolio', 'back')}>Back to portfolio</button>
                </div>)}

                {screen === 'alerts' && (<div className="scr">
                  <div className="ahead"><h2>Alerts</h2><span className="sim">Simulation</span></div>
                  <div className="seg">{['All', 'Unread', 'Bot activity'].map((f) => <button key={f} className={aFilter === f ? 'on' : ''} aria-pressed={aFilter === f} onClick={() => setAFilter(f)}>{f}{f === 'Unread' && unread > 0 && <em>{unread}</em>}</button>)}</div>
                  {shownAlerts.length === 0 ? (
                    <div className="empty"><Bell size={30} strokeWidth={1.4} /><b>You're all caught up</b><p className="muted">New simulated bot activity will appear here.</p></div>
                  ) : ['Today', 'Yesterday'].map((d) => {
                    const list = shownAlerts.filter((a) => a.day === d); if (!list.length) return null
                    return (<div key={d} className="aday"><div className="sec"><h3>{d}</h3>{d === 'Today' && unread > 0 && <button className="tlink" onClick={() => setAlerts((as) => as.map((a) => ({ ...a, unread: false })))}>Mark all as read</button>}</div>
                      <ul className="alist">{list.map((a) => (
                        <li key={a.id}><button onClick={() => { setAlerts((as) => as.map((x) => (x.id === a.id ? { ...x, unread: false } : x))); setBotId(a.bot); go('detail') }}>
                          <span className={'ak ' + a.kind} /><div><b>{a.title}</b><p>{a.body}</p><small>{a.time} · {BOTS.find((b) => b.id === a.bot).name}</small></div>{a.unread && <i className="unread" aria-label="Unread" />}
                        </button></li>))}</ul></div>)
                  })}
                </div>)}
              </div>

              {sheet && (<div className="scrim" onClick={() => setSheet(null)}>
                <div className="sheet" role="dialog" aria-modal="true" aria-labelledby="sh" onClick={(e) => e.stopPropagation()}>
                  <i className="grab" /><h3 id="sh">Pause {bots.find((b) => b.id === sheet).name}?</h3>
                  <p>The simulated bot will stop creating new orders. Its existing simulated holdings will remain unchanged.</p>
                  <button className="btn wide" onClick={confirmPause} autoFocus>Pause bot</button>
                  <button className="btn wide ghost" onClick={() => setSheet(null)}>Keep running</button>
                </div></div>)}

              {toast && <div className="toast" role="status" onMouseEnter={holdToast} onMouseLeave={releaseToast} onFocus={holdToast} onBlur={releaseToast}>{toast.msg}{toast.action && <button onClick={() => { toast.action.fn(); setToast(null) }}>{toast.action.label}</button>}</div>}

              <nav className="tabbar" aria-label="App">{APP_TABS.map(([k, l]) => (
                <button key={k} className={tabActive === k ? 'on' : ''} aria-current={tabActive === k ? 'page' : undefined} onClick={() => tabGo(k)}>
                  <TabIcon k={k} />{l}{k === 'alerts' && unread > 0 && <em>{unread}</em>}
                </button>))}</nav>
            </div>
          </div>
          <p className="cap">Interactive prototype · Sample data · Nothing here places real orders</p>
        </div>
      </section>

      <section className="wrap principles">
        <h2 data-reveal>An instrument, not a slot machine.</h2>
        <div className="pr-grid">
          {[['Precision', 'Every allocation, balance and performance figure reconciles.', 'obj-grid', 'portfolio', 'Scrub the portfolio chart'], ['Transparency', 'Inspect each strategy’s rules and simulated activity.', 'obj-dca', 'bots', 'Open a bot'], ['Control', 'Pause or resume automation without silently changing existing holdings.', 'obj-momentum', 'bots', 'Try pausing BTC Grid']].map(([t, d, img, to, cta], i) => (
            <article key={t} data-reveal style={{ '--d': i * 90 + 'ms' }}><div className="pimg"><img src={art(img)} alt="" loading="lazy" /></div><h3>{t}</h3><p>{d}</p><button className="plink" onClick={() => phoneTo(to)}>{cta} →</button></article>
          ))}
        </div>
      </section>

      <section className="loss">
        <div className="wrap loss-in">
          <div data-reveal>
            <span className="ix">Design decision</span>
            <h2>A loss deserves the same clarity.</h2>
            <p>Almost every crypto concept presents perfect returns. CryptoBot’s review screen deliberately previews a −3.20% outcome, because a trustworthy interface has to handle unpleasant results as carefully as good ones.</p>
            <button className="btn light" onClick={() => { phoneTo('create'); setTimeout(() => { setDir('fwd'); toReview() }, 60) }}>See the review screen</button>
          </div>
          <div className="loss-fig" data-reveal>
            <p className="lres num">−3.20%</p><p className="lfrom num">₹10,000 → ₹9,680</p><small className="lcap">Illustrative 30-day simulation</small>
            <Chart endDot values={BACKTEST.bot} second={BACKTEST.hold} labels={Array.from({ length: 30 }, (_, i) => 'Day ' + (i + 1))} ticks={[0, 14, 29]} w={560} h={330} yFmt={(v) => '₹' + (v / 1000).toFixed(1) + 'K'} tipFmt={inr} drawKey="loss" />
            <p className="legend"><i className="l1" /> Illustrative strategy <i className="l2" /> Hold baseline · synthetic data</p>
          </div>
        </div>
      </section>

      <footer className="foot">
        <div className="wrap">
          <div className="foot-top"><a href="#" className="brand big"><Symbol size={44} /> CryptoBot</a><p>Automation, in plain sight.</p></div>
          <p className="foot-disc">CryptoBot is a fictional product. All balances, bots, prices and results are sample data. No real trading takes place and nothing on this page is financial advice.</p>
          <p className="credit">Concept & art direction — Purnananda Mishra · UI/UX portfolio concept · 2026</p>
        </div>
      </footer>
    </div>
  )
}

function TabIcon({ k }) {
  const p = { width: 22, height: 22, viewBox: '0 0 24 24', fill: 'none', stroke: 'currentColor', strokeWidth: 1.6, strokeLinecap: 'round', strokeLinejoin: 'round', 'aria-hidden': true }
  if (k === 'portfolio') return <svg {...p}><path d="M4 18 L9 12 L13 15 L20 7" /><path d="M15 7 H20 V12" /></svg>
  if (k === 'bots') return <svg {...p}><rect x="4" y="7" width="16" height="12" rx="3" /><circle cx="12" cy="13" r="2.5" /><path d="M12 4 V7" /></svg>
  if (k === 'create') return <svg {...p}><circle cx="12" cy="12" r="8" /><path d="M12 8 V16 M8 12 H16" /></svg>
  return <svg {...p}><path d="M6 16 V11 a6 6 0 0 1 12 0 V16 L19.5 18 H4.5 Z" /><path d="M10 20.5 a2 2 0 0 0 4 0" /></svg>
}
