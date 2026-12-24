from routes.main import main_bp
from routes.item import item_bp
from routes.dashboard_api import dashboard_bp
from routes.calendar_api import calendar_bp

def register_blueprints(app):
    app.register_blueprint(main_bp)
    app.register_blueprint(item_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(calendar_bp)