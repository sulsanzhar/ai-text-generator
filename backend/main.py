import os
import functions_framework
import google.generativeai as genai

@functions_framework.http
def generate_text(request):
    # CORS
    if request.method == "OPTIONS":
        return ("", 204, {
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Methods": "POST, OPTIONS",
            "Access-Control-Allow-Headers": "Content-Type",
        })

    if request.method != "POST":
        return ({"error": "Use POST"}, 405, {"Access-Control-Allow-Origin": "*"})

    data = request.get_json(silent=True) or {}
    topic = (data.get("topic") or "").strip()
    if not topic:
        return ({"error": "topic is required"}, 400, {"Access-Control-Allow-Origin": "*"})

    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        return ({"error": "GEMINI_API_KEY env var is not set"}, 500, {"Access-Control-Allow-Origin": "*"})

    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("models/gemini-flash-latest")

    prompt = f"Write a short, clear article (8-12 sentences) about: {topic}"
    resp = model.generate_content(prompt)

    text = (getattr(resp, "text", "") or "").strip()

    return ({"result": text}, 200, {
        "Access-Control-Allow-Origin": "*",
        "Content-Type": "application/json",
    })
