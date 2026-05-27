import { useState } from "react"

import { pinsightApi } from "../api/pinsightApi"

export default function CreatePinPage() {
  const [form, setForm] = useState({
    title: "",
    description: "",
    image_url: "",
    source_url: "",
    tags: "",
  })

  const [createdPin, setCreatedPin] = useState(null)
  const [imageFile, setImageFile] = useState(null)
  const [message, setMessage] = useState("")
  const [error, setError] = useState("")
  const [loading, setLoading] = useState(false)
  const [uploading, setUploading] = useState(false)

  function updateField(event) {
    const { name, value } = event.target

    setForm((current) => ({
      ...current,
      [name]: value,
    }))
  }

  async function handleSubmit(event) {
    event.preventDefault()
    setError("")
    setMessage("")
    setLoading(true)

    try {
      const payload = {
        title: form.title,
        description: form.description || null,
        image_url: form.image_url || null,
        source_url: form.source_url || null,
        tags: form.tags || null,
      }

      const response = await pinsightApi.createPin(payload)

      setCreatedPin(response.data)
      setMessage("Pin created successfully.")
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  async function uploadImage() {
    if (!createdPin) {
      setError("Create the pin first before uploading an image.")
      return
    }

    if (!imageFile) {
      setError("Choose an image file first.")
      return
    }

    setError("")
    setMessage("")
    setUploading(true)

    try {
      const response = await pinsightApi.uploadPinImage(createdPin.id, imageFile)
      setCreatedPin(response.data)
      setMessage("Image uploaded successfully.")
    } catch (err) {
      setError(err.message)
    } finally {
      setUploading(false)
    }
  }

  return (
    <section className="page page-narrow">
      <div className="section-header">
        <p className="eyebrow">Create content</p>
        <h1>Create a new pin</h1>
        <p className="muted">
          Add metadata first, then upload an image to local storage or AWS S3 depending
          on your backend configuration.
        </p>
      </div>

      {error && <div className="alert alert-error">{error}</div>}
      {message && <div className="alert alert-success">{message}</div>}

      <div className="panel">
        <form className="form" onSubmit={handleSubmit}>
          <label>
            Title
            <input
              name="title"
              value={form.title}
              onChange={updateField}
              placeholder="Minimal Kitchen Design"
              required
            />
          </label>

          <label>
            Description
            <textarea
              name="description"
              value={form.description}
              onChange={updateField}
              placeholder="Bright kitchen with clean counters."
              rows="4"
            />
          </label>

          <label>
            Image URL, optional
            <input
              name="image_url"
              value={form.image_url}
              onChange={updateField}
              placeholder="https://example.com/image.jpg"
            />
          </label>

          <label>
            Source URL, optional
            <input
              name="source_url"
              value={form.source_url}
              onChange={updateField}
              placeholder="https://example.com/source"
            />
          </label>

          <label>
            Tags
            <input
              name="tags"
              value={form.tags}
              onChange={updateField}
              placeholder="home,kitchen,design"
            />
          </label>

          <button className="btn btn-primary full-width" disabled={loading}>
            {loading ? "Creating..." : "Create Pin"}
          </button>
        </form>
      </div>

      {createdPin && (
        <div className="panel">
          <h2>Upload image for this pin</h2>
          <p className="muted">
            Pin ID: <strong>{createdPin.id}</strong>
          </p>

          <div className="upload-row">
            <input
              type="file"
              accept="image/png,image/jpeg,image/webp,image/gif"
              onChange={(event) => setImageFile(event.target.files?.[0] || null)}
            />

            <button className="btn btn-primary" onClick={uploadImage} disabled={uploading}>
              {uploading ? "Uploading..." : "Upload Image"}
            </button>
          </div>

          {createdPin.image_url && (
            <div className="preview-box">
              <img src={createdPin.image_url} alt={createdPin.title} />
              <a href={createdPin.image_url} target="_blank" rel="noreferrer">
                Open image URL
              </a>
            </div>
          )}
        </div>
      )}
    </section>
  )
}