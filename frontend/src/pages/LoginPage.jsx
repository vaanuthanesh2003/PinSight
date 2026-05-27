import { useState } from "react"
import { Link, useNavigate } from "react-router-dom"

import { pinsightApi } from "../api/pinsightApi"

export default function LoginPage() {
  const navigate = useNavigate()

  const [form, setForm] = useState({
    email: "",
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
      const response = await pinsightApi.login(form)

      localStorage.setItem("pinsight_token", response.data.access_token)
      localStorage.setItem("pinsight_user", JSON.stringify(response.data.user))

      navigate("/")
      window.location.reload()
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <section className="auth-page">
      <div className="auth-card">
        <p className="eyebrow">Welcome back</p>
        <h1>Log in to PinSight</h1>
        <p className="muted">
          Continue building boards, saving pins, and exploring recommendations.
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
            {loading ? "Logging in..." : "Login"}
          </button>
        </form>

        <p className="auth-footer">
          New to PinSight? <Link to="/register">Create an account</Link>
        </p>
      </div>
    </section>
  )
}