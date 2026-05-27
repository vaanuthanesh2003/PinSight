import { useEffect, useState } from "react"

import { pinsightApi } from "../api/pinsightApi"

export default function PinCard({ pin, showSave = true }) {
  const [boards, setBoards] = useState([])
  const [selectedBoardId, setSelectedBoardId] = useState("")
  const [message, setMessage] = useState("")
  const token = localStorage.getItem("pinsight_token")

  useEffect(() => {
    async function loadBoards() {
      if (!token || !showSave) {
        return
      }

      try {
        const response = await pinsightApi.getBoards()
        setBoards(response.data || [])
      } catch {
        setBoards([])
      }
    }

    loadBoards()
  }, [token, showSave])

  async function savePin() {
    setMessage("")

    if (!selectedBoardId) {
      setMessage("Choose a board first.")
      return
    }

    try {
      await pinsightApi.savePinToBoard({
        pin_id: pin.id,
        board_id: Number(selectedBoardId),
      })

      setMessage("Saved to board.")
    } catch (error) {
      setMessage(error.message)
    }
  }

  return (
    <article className="pin-card">
      <div className="pin-image-wrap">
        {pin.image_url ? (
          <img src={pin.image_url} alt={pin.title} className="pin-image" />
        ) : (
          <div className="pin-placeholder">No image</div>
        )}
      </div>

      <div className="pin-body">
        <h3>{pin.title}</h3>

        {pin.description && <p>{pin.description}</p>}

        {pin.tags && (
          <div className="tag-row">
            {pin.tags.split(",").map((tag) => (
              <span key={tag.trim()} className="tag">
                {tag.trim()}
              </span>
            ))}
          </div>
        )}

        {showSave && token && (
          <div className="save-row">
            <select
              value={selectedBoardId}
              onChange={(event) => setSelectedBoardId(event.target.value)}
            >
              <option value="">Save to board...</option>
              {boards.map((board) => (
                <option key={board.id} value={board.id}>
                  {board.name}
                </option>
              ))}
            </select>

            <button className="btn btn-primary btn-small" onClick={savePin}>
              Save
            </button>
          </div>
        )}

        {message && <p className="small-message">{message}</p>}
      </div>
    </article>
  )
}