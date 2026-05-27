const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || "http://localhost:8000/api/v1"

function getToken() {
  return localStorage.getItem("pinsight_token")
}

function getAuthHeaders() {
  const token = getToken()

  if (!token) {
    return {}
  }

  return {
    Authorization: `Bearer ${token}`,
  }
}

async function request(path, options = {}) {
  const isFormData = options.body instanceof FormData

  const response = await fetch(`${API_BASE_URL}${path}`, {
    ...options,
    headers: {
      ...(isFormData ? {} : { "Content-Type": "application/json" }),
      ...getAuthHeaders(),
      ...(options.headers || {}),
    },
  })

  const data = await response.json().catch(() => null)

  if (!response.ok) {
    const message = data?.detail || data?.message || "Something went wrong"
    throw new Error(message)
  }

  return data
}

export const pinsightApi = {
  register(payload) {
    return request("/auth/register", {
      method: "POST",
      body: JSON.stringify(payload),
    })
  },

  login(payload) {
    return request("/auth/login", {
      method: "POST",
      body: JSON.stringify(payload),
    })
  },

  me() {
    return request("/auth/me")
  },

  getPins(params = {}) {
    const query = new URLSearchParams(params).toString()
    return request(`/pins${query ? `?${query}` : ""}`)
  },

  createPin(payload) {
    return request("/pins", {
      method: "POST",
      body: JSON.stringify(payload),
    })
  },

  uploadPinImage(pinId, file) {
    const formData = new FormData()
    formData.append("file", file)

    return request(`/pins/${pinId}/image`, {
      method: "POST",
      body: formData,
    })
  },

  getBoards() {
    return request("/boards")
  },

  createBoard(payload) {
    return request("/boards", {
      method: "POST",
      body: JSON.stringify(payload),
    })
  },

  getBoardPins(boardId) {
    return request(`/boards/${boardId}/pins`)
  },

  savePinToBoard(payload) {
    return request("/pin-saves", {
      method: "POST",
      body: JSON.stringify(payload),
    })
  },

  getRecommendations() {
    return request("/recommendations/me")
  },

  getPopularPins() {
    return request("/recommendations/popular")
  },

  getAnalyticsSummary() {
    return request("/analytics/me/summary")
  },
}