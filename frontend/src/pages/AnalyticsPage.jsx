import { useEffect, useState } from "react"

import { pinsightApi } from "../api/pinsightApi"
import StatCard from "../components/StatCard"

export default function AnalyticsPage() {
  const [summary, setSummary] = useState(null)
  const [error, setError] = useState("")
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    async function loadAnalytics() {
      setError("")
      setLoading(true)

      try {
        const response = await pinsightApi.getAnalyticsSummary()
        setSummary(response.data)
      } catch (err) {
        setError(err.message)
      } finally {
        setLoading(false)
      }
    }

    loadAnalytics()
  }, [])

  return (
    <section className="page">
      <div className="section-header">
        <p className="eyebrow">Activity data</p>
        <h1>Your analytics summary</h1>
        <p className="muted">
          These metrics come from the backend event tracking system.
        </p>
      </div>

      {error && <div className="alert alert-error">{error}</div>}
      {loading && <p className="muted">Loading analytics...</p>}

      {summary && (
        <div className="stats-grid">
          <StatCard label="Total Events" value={summary.total_events} />
          <StatCard label="Boards Created" value={summary.boards_created} />
          <StatCard label="Pins Created" value={summary.pins_created} />
          <StatCard label="Pins Saved" value={summary.pins_saved} />
          <StatCard label="Searches" value={summary.searches_performed} />
          <StatCard label="Pins Viewed" value={summary.pins_viewed} />
        </div>
      )}
    </section>
  )
}