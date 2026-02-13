import { UsageChart } from '../charts/UsageChart'

const usage = [
  { day: 'Mon', minutes: 110, risk: 0.2 },
  { day: 'Tue', minutes: 145, risk: 0.35 },
  { day: 'Wed', minutes: 180, risk: 0.6 },
  { day: 'Thu', minutes: 170, risk: 0.5 },
  { day: 'Fri', minutes: 205, risk: 0.72 },
  { day: 'Sat', minutes: 240, risk: 0.81 },
  { day: 'Sun', minutes: 160, risk: 0.42 },
]

const alerts = [
  { time: '2026-02-11 18:22', event: 'Toxic text detected in chat', severity: 'high' },
  { time: '2026-02-12 09:03', event: 'Unsafe image classification', severity: 'critical' },
]

export function Dashboard() {
  return (
    <main className="layout">
      <h1>Responsible Screen-Time Parent Dashboard</h1>
      <section className="card">
        <h2>Weekly Screen Time</h2>
        <UsageChart data={usage} />
      </section>
      <section className="grid">
        <article className="card">
          <h3>Risk Trend</h3>
          <ul>
            {usage.map((item) => (
              <li key={item.day}>{item.day}: {(item.risk * 100).toFixed(0)}%</li>
            ))}
          </ul>
        </article>
        <article className="card">
          <h3>Live Alerts</h3>
          <ul>
            {alerts.map((alert) => (
              <li key={alert.time}>{alert.time} — {alert.event} ({alert.severity})</li>
            ))}
          </ul>
        </article>
      </section>
    </main>
  )
}
