import { useEffect, useState } from "react"

import { pinsightApi } from "../api/pinsightApi"
import { Link } from "react-router-dom"

export default function BoardsPage() {
  const [boards, setBoards] = useState([])
  const [form, setForm] = useState({
    name: "",
    description: "",
    visibility: "PRIVATE",
  })

  const [error, setError] = useState("")
  const [message, setMessage] = useState("")
  const [loading, setLoading] = useState(true)

  async function loadBoards() {
    setError("")
    setLoading(true)

    try {
      const response = await pinsightApi.getBoards()
      setBoards(response.data || [])
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    loadBoards()
  }, [])

  function updateField(event) {
    const { name, value } = event.target

    setForm((current) => ({
      ...current,
      [name]: value,
    }))
  }

  async function createBoard(event) {
    event.preventDefault()
    setError("")
    setMessage("")

    try {
      await pinsightApi.createBoard({
        name: form.name,
        description: form.description || null,
        visibility: form.visibility,
      })

      setForm({
        name: "",
        description: "",
        visibility: "PRIVATE",
      })

      setMessage("Board created successfully.")
      loadBoards()
    } catch (err) {
      setError(err.message)
    }
  }

  return (
    <section className="page">
      <div className="section-header">
        <p className="eyebrow">Organize ideas</p>
        <h1>Your boards</h1>
        <p className="muted">
          Create boards, then save pins from the feed into them.
        </p>
      </div>

      {error && <div className="alert alert-error">{error}</div>}
      {message && <div className="alert alert-success">{message}</div>}

      <div className="two-column">
        <div className="panel">
          <h2>Create board</h2>

          <form className="form" onSubmit={createBoard}>
            <label>
              Board name
              <input
                name="name"
                value={form.name}
                onChange={updateField}
                placeholder="Home Ideas"
                required
              />
            </label>

            <label>
              Description
              <textarea
                name="description"
                value={form.description}
                onChange={updateField}
                rows="4"
                placeholder="Design ideas for my future home."
              />
            </label>

            <label>
              Visibility
              <select
                name="visibility"
                value={form.visibility}
                onChange={updateField}
              >
                <option value="PRIVATE">Private</option>
                <option value="PUBLIC">Public</option>
              </select>
            </label>

            <button className="btn btn-primary full-width">Create Board</button>
          </form>
        </div>

        <div className="panel">
          <h2>Existing boards</h2>

          {loading && <p className="muted">Loading boards...</p>}

          {!loading && boards.length === 0 && (
            <p className="muted">No boards yet. Create your first board.</p>
          )}

          <div className="board-list">
            {boards.map((board) => (
              <div className="board-card" key={board.id}>
                <div>
                    <h3>{board.name}</h3>
                    <p>{board.description || "No description"}</p>
                </div>

                <div className="board-card-actions">
                    <span className="pill">{board.visibility}</span>
                    <Link className="btn btn-secondary btn-small" to={`/boards/${board.id}`}>
                    View Board
                    </Link>
                </div>
                </div>
                ))}
          </div>
        </div>
      </div>
    </section>
  )
}