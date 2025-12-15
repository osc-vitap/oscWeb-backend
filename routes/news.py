from flask import Blueprint, request, jsonify
from models.db import db
from models.news import News
from datetime import datetime

news_bp = Blueprint("news", __name__, url_prefix="/api/news")

#get automation
@news_bp.route("/fetch", methods=["GET"], strict_slashes=False)
def fetch_news():
    # mock scraped news
    scraped_news = [
        {
            "title": "Linux Kernel 6.10 Released",
            "source": "https://kernel.org",
            "content": "New performance improvements and bug fixes"
        },
        {
            "title": "Python 3.13 Features",
            "source": "https://python.org",
            "content": "New optimizations and syntax improvements"
        }
    ]

    inserted = 0
    for item in scraped_news:
        # to prevent duplicates
        if not News.query.filter_by(source=item["source"]).first():
            news = News(
                title=item["title"],
                source=item["source"],
                content=item["content"],
                date=datetime.utcnow()
            )
            db.session.add(news)
            inserted += 1

    db.session.commit()

    return {
        "message": f"{inserted} news items fetched and stored"
    }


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
