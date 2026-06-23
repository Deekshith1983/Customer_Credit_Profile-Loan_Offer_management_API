from flask import Flask

from config import Config
from database.db import db

from middleware.request_logger import register_request_logger
from utils.exceptions import register_error_handlers

from routes.customer_routes import customer_bp
from routes.credit_gap_routes import credit_gap_bp
from routes.offer_routes import offer_bp


def create_app():
    app = Flask(__name__)

    # Load configuration
    app.config.from_object(Config)

    # Initialize database
    db.init_app(app)

    # Create database tables
    with app.app_context():
        from models.customer import Customer
        from models.credit_gap import CreditGap
        from models.offer import Offer

        db.create_all()

    # Register middleware
    register_request_logger(app)

    # Register global exception handlers
    register_error_handlers(app)

    # Register blueprints
    app.register_blueprint(customer_bp)
    app.register_blueprint(credit_gap_bp)
    app.register_blueprint(offer_bp)

    return app


app = create_app()


if __name__ == "__main__":
    app.run(
        host=Config.HOST,
        port=Config.PORT,
        debug=Config.DEBUG
    )