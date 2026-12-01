 Smart News Aggregator

A responsive web application for discovering,
summarizing and saving news from multiple sources.

  Features

- NewsAPI integration
- Unified article schema normalization
- Category-based news filtering
- Global news filtering
- Keyword search
- Infinite scrolling
- Article reading interface
- Three-bullet article summarization
- Sentiment analysis
- User-specific bookmarks
- User-specific reading history
- Persistent MongoDB storage
- Responsive user interface

 Technologies Used

- Python and Flask
- HTML, CSS and JavaScript
- MongoDB and PyMongo
- NewsAPI

 Setup Instructions

1. Clone the repository:

   ```bash
   git clone https://github.com/MonikaV210/News-Aggregator.git
   cd News-Aggregator
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Install and start MongoDB.

4. Create a `.env` file with the following configuration:

   ```env
   NEWS_API_KEY=your_api_key
   SECRET_KEY=your_random_secret_key
   MONGO_URI=mongodb://localhost:27017
   ```

   Use a strong, randomly generated secret key to maintain
   persistent user sessions.

5. Run the application:

   ```bash
   python app.py
   ```

6. Open http://127.0.0.1:5000/

 Additional Features

- Keyword Search: Find articles based on user queries.
- Sentiment Analysis: Classify news as Positive, Negative
  or Neutral using keyword-based analysis.

 Summarization Engine

The backend simulates an AI summarization request using
extractive text processing and generates three bullet points.

  Security

API keys and session secrets are stored in environment
variables and excluded from GitHub using `.gitignore`.

  Limitations

Full article content depends on NewsAPI availability.
Users can access the original article through its source link.
Global news filtering uses keyword-based search.
