import { Link, NavLink, useNavigate } from "react-router-dom"

export default function Navbar() {
  const navigate = useNavigate()
  const token = localStorage.getItem("pinsight_token")

  function logout() {
    localStorage.removeItem("pinsight_token")
    localStorage.removeItem("pinsight_user")
    navigate("/login")
  }

  return (
    <header className="navbar">
      <Link to="/" className="brand">
        <span className="brand-mark">P</span>
        <span>PinSight</span>
      </Link>

      <nav className="nav-links">
        <NavLink to="/">Feed</NavLink>

        {token && (
          <>
            <NavLink to="/create-pin">Create Pin</NavLink>
            <NavLink to="/boards">Boards</NavLink>
            <NavLink to="/recommendations">Recommendations</NavLink>
            <NavLink to="/analytics">Analytics</NavLink>
          </>
        )}
      </nav>

      <div className="nav-actions">
        {token ? (
          <button type="button" className="btn btn-secondary" onClick={logout}>
            Logout
          </button>
        ) : (
          <>
            <Link className="btn btn-secondary" to="/login">
              Login
            </Link>
            <Link className="btn btn-primary" to="/register">
              Register
            </Link>
          </>
        )}
      </div>
    </header>
  )
}