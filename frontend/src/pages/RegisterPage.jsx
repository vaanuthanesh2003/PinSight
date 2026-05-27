import { useState } from "react"
import { Link, useNavigate } from "react-router-dom"

import { pinsightApi } from "../api/pinsightApi"

export default function RegisterPage() {
  const navigate = useNavigate()

  const [form, setForm] = useState({
    email: "",
    username: "",
    full_name: "",
    password: "",
  })

  const [error, setError] = useState("")
  const [loading, setLoading] = useState(false)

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
    setLoading(true)

    try {
      await pinsightApi.register(form)
      navigate("/login")
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <section className="auth-page">
      <div className="auth-card">
        <p className="eyebrow">Start discovering</p>
        <h1>Create your PinSight account</h1>
        <p className="muted">
          Build a small discovery profile with pins, boards, saves, and recommendations.
        </p>

        {error && <div className="alert alert-error">{error}</div>}

        <form className="form" onSubmit={handleSubmit}>
          <label>
            Email
            <input
              name="email"
              type="email"
              value={form.email}
              onChange={updateField}
              placeholder="you@example.com"
              required
            />
          </label>

          <label>
            Username
            <input
              name="username"
              value={form.username}
              onChange={updateField}
              placeholder="vaanathy"
              required
            />
          </label>

          <label>
            Full name
            <input
              name="full_name"
              value={form.full_name}
              onChange={updateField}
              placeholder="Vaanathy Thanesh"
            />
          </label>

          <label>
            Password
            <input
              name="password"
              type="password"
              value={form.password}
              onChange={updateField}
              placeholder="StrongPassword123"
              required
            />
          </label>

          <button className="btn btn-primary full-width" disabled={loading}>
            {loading ? "Creating account..." : "Register"}
          </button>
        </form>

        <p className="auth-footer">
          Already have an account? <Link to="/login">Login</Link>
        </p>
      </div>
    </section>
  )
}