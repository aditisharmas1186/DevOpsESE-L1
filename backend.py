from flask import Flask, jsonify
from flask_cors import CORS
from datetime import datetime

app = Flask(__name__)
CORS(app)

# Mock news data
news_articles = [
    {"id": 1, "title": "Kubernetes 1.30 Released", "author": "K8s Team", "date": "2024-04-17"},
    {"id": 2, "title": "Python 3.12 New Features", "author": "Python Devs", "date": "2024-04-15"},
    {"id": 3, "title": "Docker Best Practices 2024", "author": "DevOps Weekly", "date": "2024-04-10"},
]

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({"status": "healthy", "timestamp": datetime.now().isoformat()})

@app.route('/api/news', methods=['GET'])
def get_news():
    return jsonify({"success": True, "data": news_articles, "count": len(news_articles)})

@app.route('/api/news/<int:news_id>', methods=['GET'])
def get_news_by_id(news_id):
    article = next((item for item in news_articles if item["id"] == news_id), None)
    if article:
        return jsonify({"success": True, "data": article})
    return jsonify({"success": False, "error": "Article not found"}), 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
