import { useEffect, useState } from "react"
import { Link, useParams } from "react-router-dom"

import { pinsightApi } from "../api/pinsightApi"
import PinCard from "../components/PinCard"

export default function BoardDetailPage() {
  const { boardId } = useParams()

  const [savedPins, setSavedPins] = useState([])
  const [error, setError] = useState("")
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    async function loadBoardPins() {
      setError("")
      setLoading(true)

      try {
        const response = await pinsightApi.getBoardPins(boardId)
        setSavedPins(response.data || [])
      } catch (err) {
        setError(err.message)
      } finally {
        setLoading(false)
      }
    }

    loadBoardPins()
  }, [boardId])

  return (
    <section className="page">
      <div className="section-header">
        <p className="eyebrow">Saved board</p>
        <h1>Board #{boardId}</h1>
        <p className="muted">
          These are the pins saved into this board.
        </p>

        <Link to="/boards" className="btn btn-secondary inline-button">
          Back to Boards
        </Link>
      </div>

      {error && <div className="alert alert-error">{error}</div>}

      {loading && <p className="muted">Loading board pins...</p>}

      {!loading && savedPins.length === 0 && (
        <div className="empty-state">
          <h2>No pins saved yet</h2>
          <p>Go to the feed and save pins into this board.</p>
        </div>
      )}

      <div className="pin-grid">
        {savedPins.map((item) => (
          <PinCard key={item.id} pin={item.pin} showSave={false} />
        ))}
      </div>
    </section>
  )
}