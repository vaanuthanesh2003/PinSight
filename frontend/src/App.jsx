import { Navigate, Route, Routes } from "react-router-dom"

import Navbar from "./components/Navbar"
import AnalyticsPage from "./pages/AnalyticsPage"
import BoardsPage from "./pages/BoardsPage"
import CreatePinPage from "./pages/CreatePinPage"
import HomeFeedPage from "./pages/HomeFeedPage"
import LoginPage from "./pages/LoginPage"
import RecommendationsPage from "./pages/RecommendationsPage"
import RegisterPage from "./pages/RegisterPage"
import BoardDetailPage from "./pages/BoardDetailPage"

function isLoggedIn() {
  return Boolean(localStorage.getItem("pinsight_token"))
}

function ProtectedRoute({ children }) {
  if (!isLoggedIn()) {
    return <Navigate to="/login" replace />
  }

  return children
}

export default function App() {
  return (
    <div className="app-shell">
      <Navbar />

      <main className="main-content">
        <Routes>
          <Route path="/" element={<HomeFeedPage />} />
          <Route path="/login" element={<LoginPage />} />
          <Route path="/register" element={<RegisterPage />} />

          <Route
            path="/create-pin"
            element={
              <ProtectedRoute>
                <CreatePinPage />
              </ProtectedRoute>
            }
          />

          <Route
            path="/boards"
            element={
              <ProtectedRoute>
                <BoardsPage />
              </ProtectedRoute>
            }
          />

          <Route
            path="/recommendations"
            element={
              <ProtectedRoute>
                <RecommendationsPage />
              </ProtectedRoute>
            }
          />

          <Route
            path="/analytics"
            element={
              <ProtectedRoute>
                <AnalyticsPage />
              </ProtectedRoute>
            }
          />
          <Route
            path="/boards/:boardId"
            element={
            <ProtectedRoute>
            <BoardDetailPage />
            </ProtectedRoute>
          }
          />
        </Routes>
      </main>
    </div>
  )
}