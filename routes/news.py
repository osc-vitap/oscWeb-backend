from flask import Blueprint, request, jsonify
from models.db import db
from models.news import News
from datetime import datetime

news_bp = Blueprint("news", __name__, url_prefix="/api/news")

#for frontend
@news_bp.route("", methods=["GET"])
def get_news():
    limit = request.args.get("limit", 5, type=int)

    news_list = (
        News.query
        .order_by(News.date.desc())
        .limit(limit)
        .all()
    )

    return jsonify([
        {
            "id": n.id,
            "title": n.title,
            "source": n.source,
            "content": n.content,
            "date": n.date.isoformat()
        }
        for n in news_list
    ])

@news_bp.route("/<int:news_id>", methods=["GET"])
def get_single_news(news_id):
    news = News.query.get_or_404(news_id)

    return {
        "id": news.id,
        "title": news.title,
        "source": news.source,
        "content": news.content,
        "date": news.date.isoformat()
    }
