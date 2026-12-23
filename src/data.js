// All values are fictional sample data, kept internally consistent.
export const inr = (n, d = 0) => '₹' + Math.abs(n).toLocaleString('en-IN', { maximumFractionDigits: d, minimumFractionDigits: d })
export const signed = (n) => (n >= 0 ? '+' : '−') + inr(n)
export const pct = (n, d = 2) => (n >= 0 ? '+' : '−') + Math.abs(n).toFixed(d) + '%'
export const lakh = (n) => '₹' + (n / 100000).toFixed(2) + 'L'
export const art = (n) => `/art/${n}.webp`

export const TOTAL = 616180

// Builds a smooth deterministic series that starts at `from` and ends exactly at TOTAL.
function series(from, n, wobble, seed) {
  let s = seed
  const rnd = () => { s = (s * 9301 + 49297) % 233280; return s / 233280 - 0.5 }
  const pts = []
  for (let i = 0; i < n; i++) {
    const t = i / (n - 1)
    const base = from + (TOTAL - from) * t
    const noise = i === 0 || i === n - 1 ? 0 : rnd() * wobble * Math.sin(Math.PI * t) * 2
    pts.push(Math.round(base + noise))
  }
  return pts
}

const days = (n, step = 1) => Array.from({ length: n }, (_, i) => {
  const d = new Date(2026, 11, 23 - (n - 1 - i) * step)
  return d.toLocaleDateString('en-IN', { day: 'numeric', month: 'short' })
})

export const PERIODS = {
  '1D': { values: series(614900, 25, 1600, 7), labels: Array.from({ length: 25 }, (_, i) => String(i).padStart(2, '0') + ':00'), ticks: [0, 6, 12, 18, 24] },
  '7D': { values: [600000, 607500, 603000, 613100, 608800, 619200, 616180], labels: ['Thu', 'Fri', 'Sat', 'Sun', 'Mon', 'Tue', 'Wed'], ticks: [0, 2, 4, 6] },
  '30D': { values: series(589400, 30, 7000, 3), labels: days(30), ticks: [0, 10, 20, 29] },
  '90D': { values: series(640200, 46, 14000, 11), labels: days(46, 2), ticks: [0, 15, 30, 45] },
}

export const HOLDINGS = [
  { sym: 'BTC', name: 'Bitcoin', value: 341250, token: 'tok-btc' },
  { sym: 'ETH', name: 'Ethereum', value: 198250, token: 'tok-eth' },
  { sym: 'SOL', name: 'Solana', value: 66360, token: 'tok-sol' },
  { sym: 'USDT', name: 'Tether', value: 10320, token: 'tok-usdt' },
]

export const BOTS = [
  { id: 'grid', name: 'BTC Grid', kind: 'Range-based strategy', type: 'Grid', pair: 'BTC / INR', alloc: 50000, pnl: 1240, running: true,
    pnlSeries: [0, 380, -220, 580, 410, 1500, 1240],
    settings: [['Lower price boundary', '₹75,00,000'], ['Upper price boundary', '₹85,00,000'], ['Grid levels', '12'], ['Allocated capital', '₹50,000'], ['Initialisation', 'Manual']],
    activity: [['Grid buy condition triggered', '10:42'], ['Grid sell condition triggered', '09:18'], ['Price outside configured range', 'Yesterday']] },
  { id: 'dca', name: 'ETH DCA', kind: 'Scheduled strategy', type: 'DCA', pair: 'ETH / INR', alloc: 40000, pnl: -380, running: true,
    pnlSeries: [0, -120, 90, -260, -180, -420, -380],
    settings: [['Amount per purchase', '₹2,000'], ['Frequency', 'Daily · 09:00'], ['Duration', '20 purchases'], ['Allocated capital', '₹40,000'], ['Initialisation', 'Scheduled']],
    activity: [['Scheduled simulation completed', '09:00'], ['Scheduled simulation completed', 'Yesterday'], ['Bot created', '16 Dec']] },
  { id: 'sol', name: 'SOL Momentum', kind: 'Signal-based strategy', type: 'Momentum', pair: 'SOL / INR', alloc: 20000, pnl: -620, running: false,
    pnlSeries: [0, 210, 340, -90, -310, -560, -620],
    settings: [['Signal type', 'Moving-average cross'], ['Lookback period', '14 days'], ['Entry condition', 'Fast MA above slow MA'], ['Exit condition', 'Fast MA below slow MA'], ['Allocated capital', '₹20,000']],
    activity: [['Bot paused', 'Yesterday · 18:24'], ['Exit signal triggered', 'Yesterday · 11:05'], ['Entry signal triggered', '20 Dec']] },
]

export const STRATEGIES = [
  { id: 'Grid', desc: 'Simulates orders across a configured price range.' },
  { id: 'DCA', desc: 'Simulates fixed-amount purchases at scheduled intervals.' },
  { id: 'Momentum', desc: 'Simulates orders when configured trend signals are triggered.' },
]

// Illustrative 30-day backtest on synthetic prices: 10,000 → 9,680 (−3.20%)
export const BACKTEST = {
  bot: [10000, 10060, 10120, 10040, 9990, 10080, 10150, 10110, 10010, 9920, 9870, 9940, 9990, 9910, 9830, 9760, 9800, 9870, 9820, 9740, 9690, 9650, 9710, 9760, 9700, 9640, 9600, 9630, 9660, 9680],
  hold: [10000, 10110, 10230, 10080, 9950, 10140, 10290, 10200, 9990, 9810, 9700, 9840, 9950, 9790, 9620, 9480, 9560, 9700, 9600, 9430, 9330, 9260, 9380, 9480, 9360, 9240, 9160, 9220, 9290, 9330],
}

export const ALERTS = [
  { id: 1, day: 'Today', title: 'Price outside grid range', body: 'BTC Grid did not trigger simulated orders outside its configured boundaries.', time: '10:42', bot: 'grid', kind: 'range', unread: true },
  { id: 2, day: 'Today', title: 'Scheduled simulation completed', body: 'ETH DCA recorded its scheduled demo purchase.', time: '09:00', bot: 'dca', kind: 'done', unread: true },
  { id: 3, day: 'Yesterday', title: 'Bot paused', body: 'SOL Momentum is no longer generating simulated orders.', time: '18:24', bot: 'sol', kind: 'pause', unread: false },
]
