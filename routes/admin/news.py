from flask import Blueprint, request, jsonify
from models.db import db
from models.news import News
from middlewares.auth import auth_required
from middlewares.admin import admin_required
from datetime import datetime

admin_news_bp = Blueprint("admin_news", __name__, url_prefix="/admin/news")

# ADMIN: fetch automation
@admin_news_bp.route("/fetch", methods=["POST"])
@auth_required
@admin_required
def fetch_news_admin():
    scraped_news = [
        {
            "title": "Linux Kernel 6.10 Released(Patch 2)",
            "source": "https://kernel.org/v2",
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
        if not News.query.filter_by(title=item["title"]).first():
            news = News(
                title=item["title"],
                source=item["source"],
                content=item["content"],
                date=datetime.utcnow()
            )
            db.session.add(news)
            inserted += 1

    db.session.commit()
    return jsonify({"message": f"{inserted} news items inserted"}), 201

# CREATE news
@admin_news_bp.route("", methods=["POST"])
@auth_required
@admin_required
def create_news():
    data = request.json

    news = News(
        title=data.get("title"),
        source=data.get("source"),
        content=data.get("content")
    )

    db.session.add(news)
    db.session.commit()

    return jsonify({"message": "News created", "id": news.id}), 201


# UPDATE news
@admin_news_bp.route("/<int:news_id>", methods=["PUT"])
@auth_required
@admin_required
def update_news(news_id):
    news = News.query.get_or_404(news_id)
    data = request.json

    news.title = data.get("title", news.title)
    news.source = data.get("source", news.source)
    news.content = data.get("content", news.content)

    db.session.commit()

    return jsonify({"message": "News updated successfully"})



# DELETE news
@admin_news_bp.route("/<int:news_id>", methods=["DELETE"])
@auth_required
@admin_required
def delete_news(news_id):
    news = News.query.get_or_404(news_id)

    db.session.delete(news)
    db.session.commit()

    return jsonify({"message": "News deleted"})
