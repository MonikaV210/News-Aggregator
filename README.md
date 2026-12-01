 News Aggregator

A responsive web application that fetches and displays news articles from multiple sources using NewsAPI.

  Features
- NewsAPI integration
- Responsive news cards
- Article images, titles and descriptions
- Links to original articles
- Pagination
- Server-side API requests
- Secure API key management using environment variables

  Technologies Used
- Python
- Flask
- HTML, CSS and JavaScript
- NewsAPI

 Setup Instructions
1. Clone the repository.
2. Install dependencies using `pip install -r requirements.txt`.
3. Create a `.env` file and configure your NewsAPI key using the environment variable expected in `app.py`.
4. Run `python app.py`.
5. Open `http://127.0.0.1:5000/` in your browser.

## Architecture
The Flask backend fetches news articles from NewsAPI. The frontend displays the articles in a responsive card layout.
