from flask import Flask, render_template, jsonify, request
import requests
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/health")
def health():
    return jsonify({"status": "running"})

@app.route("/api/news")
def get_news():
    api_key = os.getenv("NEWS_API_KEY")

    if not api_key:
        return jsonify({"error": "API key missing"}), 500

    try:
        response = requests.get(
            "https://newsapi.org/v2/top-headlines",
            params={
                "country": "us",
                "pageSize": 10,
                "page": request.args.get("page", 1),
                "apiKey": api_key
            },
            timeout=10
        )

        return jsonify(response.json()), response.status_code

    except requests.RequestException:
        return jsonify({"error": "Unable to fetch news"}), 502

if __name__ == "__main__":
    app.run(debug=True)