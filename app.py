from flask import Flask
from config import Config
from models import db
from routes.news import news_bp
from routes.events import events_bp
from routes.members import members_bp
from routes.projects import projects_bp
from routes.test_admin import test_bp
from routes.admin.news import admin_news_bp
from routes.admin.events import admin_events_bp
from routes.admin.projects import admin_projects_bp
from routes.admin.members import admin_members_bp

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)
app.register_blueprint(events_bp)
app.register_blueprint(news_bp)
app.register_blueprint(members_bp)
app.register_blueprint(projects_bp)
app.register_blueprint(test_bp)
app.register_blueprint(admin_news_bp)
app.register_blueprint(admin_events_bp)
app.register_blueprint(admin_projects_bp)
app.register_blueprint(admin_members_bp)
#print(app.url_map)



@app.route("/")
def home():
    return {"message": "OSC Backend Running"}

if __name__ == "__main__":
    with app.app_context():
        db.create_all()   # creates tables from schema
    app.run(debug=True)


