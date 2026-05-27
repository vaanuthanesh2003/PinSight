import { useEffect, useState } from "react"

import { pinsightApi } from "../api/pinsightApi"
import PinCard from "../components/PinCard"

export default function RecommendationsPage() {
  const [recommendations, setRecommendations] = useState([])
  const [popularPins, setPopularPins] = useState([])
  const [error, setError] = useState("")
  const [loading, setLoading] = useState(true)

  async function loadRecommendations() {
    setError("")
    setLoading(true)

    try {
      const [recommendedResponse, popularResponse] = await Promise.all([
        pinsightApi.getRecommendations(),
        pinsightApi.getPopularPins(),
      ])

      setRecommendations(recommendedResponse.data || [])
      setPopularPins(popularResponse.data || [])
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    loadRecommendations()
  }, [])

  return (
    <section className="page">
      <div className="section-header">
        <p className="eyebrow">Personalization</p>
        <h1>Recommendations</h1>
        <p className="muted">
          Recommendations are based on the tags of pins you have saved to your boards.
        </p>
      </div>

      {error && <div className="alert alert-error">{error}</div>}
      {loading && <p className="muted">Loading recommendations...</p>}

      {!loading && (
        <>
          <h2 className="subheading">Recommended for you</h2>

          {recommendations.length === 0 ? (
            <div className="empty-state">
              <h2>No recommendations yet</h2>
              <p>
                Save a few pins to your boards first. PinSight will use their tags
                to recommend similar content.
              </p>
            </div>
          ) : (
            <div className="pin-grid">
              {recommendations.map((item) => (
                <div key={item.pin.id} className="recommendation-wrap">
                  <PinCard pin={item.pin} />
                  <div className="reason-box">
                    <strong>Why this?</strong>
                    <p>
                      Matched tags:{" "}
                      {item.reason.matched_tags.length > 0
                        ? item.reason.matched_tags.join(", ")
                        : "None"}
                    </p>
                    <p>Score: {item.reason.score}</p>
                  </div>
                </div>
              ))}
            </div>
          )}

          <h2 className="subheading">Popular pins</h2>

          <div className="pin-grid">
            {popularPins.map((item) => (
              <div key={item.pin.id} className="recommendation-wrap">
                <PinCard pin={item.pin} />
                <div className="reason-box">
                  <strong>{item.save_count}</strong> saves
                </div>
              </div>
            ))}
          </div>
        </>
      )}
    </section>
  )
}