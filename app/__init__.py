"""Flask 앱 팩토리."""
from flask import Flask


def create_app() -> Flask:
    app = Flask(__name__)

    from app.routes.pages import bp as pages_bp
    from app.routes.api import bp as api_bp

    app.register_blueprint(pages_bp)
    app.register_blueprint(api_bp, url_prefix="/api")
    return app
