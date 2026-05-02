const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8000";

export async function analyzeContent({ claim, contentType, region }) {
  const response = await fetch(`${API_BASE_URL}/api/analyze`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({
      claim,
      content_type: contentType,
      region
    })
  });

  const payload = await response.json().catch(() => ({}));

  if (!response.ok) {
    const message = payload.detail || "Unable to analyze content. Please check backend/API settings.";
    throw new Error(typeof message === "string" ? message : "Invalid request.");
  }

  return payload;
}
