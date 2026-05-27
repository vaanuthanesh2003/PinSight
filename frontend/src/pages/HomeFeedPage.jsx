import { useEffect, useState } from "react"

import { pinsightApi } from "../api/pinsightApi"
import PinCard from "../components/PinCard"

export default function HomeFeedPage() {
  const [pins, setPins] = useState([])
  const [search, setSearch] = useState("")
  const [tag, setTag] = useState("")
  const [error, setError] = useState("")
  const [loading, setLoading] = useState(true)

  async function loadPins(filters = {}) {
    setError("")
    setLoading(true)

    try {
      const response = await pinsightApi.getPins({
        limit: 50,
        offset: 0,
        ...filters,
      })

      setPins(response.data || [])
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    loadPins()
  }, [])

  function handleSearch(event) {
    event.preventDefault()

    const filters = {}

    if (search.trim()) {
      filters.search = search.trim()
    }

    if (tag.trim()) {
      filters.tag = tag.trim()
    }

    loadPins(filters)
  }

  function clearFilters() {
    setSearch("")
    setTag("")
    loadPins()
  }

  return (
    <section className="page">
      <div className="hero-card">
        <div>
          <p className="eyebrow">PinSight Feed</p>
          <h1>Discover, save, and organize ideas.</h1>
          <p className="muted">
            A Pinterest-inspired demo app showing backend APIs, recommendations,
            image storage, event tracking, and analytics.
          </p>
        </div>
      </div>

      <form className="filter-bar" onSubmit={handleSearch}>
        <input
          value={search}
          onChange={(event) => setSearch(event.target.value)}
          placeholder="Search pins..."
        />

        <input
          value={tag}
          onChange={(event) => setTag(event.target.value)}
          placeholder="Filter by tag..."
        />

        <button className="btn btn-primary">Search</button>
        <button type="button" className="btn btn-secondary" onClick={clearFilters}>
          Clear
        </button>
      </form>

      {error && <div className="alert alert-error">{error}</div>}
      {loading && <p className="muted">Loading pins...</p>}

      {!loading && pins.length === 0 && (
        <div className="empty-state">
          <h2>No pins found yet</h2>
          <p>Create your first pin or try a different search.</p>
        </div>
      )}

      <div className="pin-grid">
        {pins.map((pin) => (
          <PinCard key={pin.id} pin={pin} />
        ))}
      </div>
    </section>
  )
}