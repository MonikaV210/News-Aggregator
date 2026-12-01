from flask import Flask, render_template, jsonify, request, session
import requests
import os
import re
import uuid
from dotenv import load_dotenv
from pymongo import MongoClient
from pymongo.errors import PyMongoError

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY") or os.urandom(32)

client = MongoClient(
    os.getenv("MONGO_URI", "mongodb://localhost:27017"),
    serverSelectionTimeoutMS=3000
)

db = client["news_aggregator"]

@app.before_request
def identify_user():
    if "user_id" not in session:
        session["user_id"] = str(uuid.uuid4())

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

    page = request.args.get("page", 1, type=int)
    category = request.args.get("category", "general")
    search = request.args.get("q", "").strip()

    categories = {
        "tech": "technology",
        "finance": "business",
        "global": "general",
        "sports": "sports"
    }

    params = {
        "pageSize": 10,
        "page": max(1, page),
        "apiKey": api_key
    }

    if search:
        endpoint = "everything"
        params["q"] = search
        params["sortBy"] = "publishedAt"
        params["language"] = "en"
    else:
        endpoint = "top-headlines"
        params["country"] = "us"
        params["category"] = categories.get(
            category, "general"
        )

    try:
        response = requests.get(
            f"https://newsapi.org/v2/{endpoint}",
            params=params,
            timeout=10
        )

        return jsonify(response.json()), response.status_code

    except requests.RequestException:
        return jsonify({"error": "Unable to fetch news"}), 502


@app.route("/api/summarize", methods=["POST"])
def summarize():
    data = request.get_json(silent=True) or {}

    text = " ".join(
        str(data.get(key) or "")
        for key in ["title", "description", "content"]
    )

    text = re.sub(r"\[\+\d+ chars\]", "", text)

    sentences = re.split(r"(?<=[.!?])\s+", text)

    summary = list(dict.fromkeys(
        s.strip() for s in sentences if s.strip()
    ))[:3]

    while len(summary) < 3:
        summary.append("No additional information available.")

    return jsonify({"summary": summary})


@app.route("/api/sentiment", methods=["POST"])
def sentiment():
    data = request.get_json(silent=True) or {}
    text = str(data.get("text") or "").lower()
    words = re.findall(r"\b\w+\b", text)

    positive = [
        "success", "growth", "win", "good",
        "improve", "gain", "achievement", "progress"
    ]

    negative = [
        "crisis", "loss", "death", "war",
        "attack", "decline", "failure", "disaster"
    ]

    score = sum(w in positive for w in words)
    score -= sum(w in negative for w in words)

    result = "Neutral"

    if score > 0:
        result = "Positive"
    elif score < 0:
        result = "Negative"

    return jsonify({"sentiment": result})


@app.route("/api/<collection>", methods=["GET", "POST"])
def save_articles(collection):

    if collection not in ["bookmarks", "history"]:
        return jsonify({"error": "Invalid collection"}), 404

    user_id = session["user_id"]

    try:
        if request.method == "POST":
            article = request.get_json(silent=True) or {}

            if not article.get("url"):
                return jsonify({"error": "Article URL required"}), 400

            record = {
                "user_id": user_id,
                "title": article.get("title"),
                "url": article.get("url"),
                "description": article.get("description"),
                "urlToImage": article.get("urlToImage")
            }

            db[collection].update_one(
                {
                    "user_id": user_id,
                    "url": article["url"]
                },
                {"$set": record},
                upsert=True
            )

            return jsonify({"message": "Article saved"})

        articles = list(
            db[collection].find(
                {"user_id": user_id},
                {"_id": 0, "user_id": 0}
            )
        )

        return jsonify({"articles": articles})

    except PyMongoError:
        return jsonify({
            "error": "MongoDB connection unavailable"
        }), 503


if __name__ == "__main__":
    app.run(debug=True)