from flask import Flask
from models.user import db
from routes.auth import auth_bp
from routes.dashboard import dashboard_bp
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

with app.app_context():
    db.create_all()

app.register_blueprint(auth_bp)
app.register_blueprint(dashboard_bp)

@app.route("/health")
def health():
    return {
        "status": "healthy",
        "application": "Multi Cloud Deployment Platform"
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)