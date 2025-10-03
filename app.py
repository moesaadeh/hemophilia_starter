from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_marshmallow import Marshmallow
from config import Config

# Initialize extensions (created here, initialized in create_app)
db = SQLAlchemy()
ma = Marshmallow()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Bind extensions
    db.init_app(app)
    ma.init_app(app)

    # Import models so tables are registered with SQLAlchemy
    from models import patient, infusion, bleed, lab  # noqa: F401

    # Register blueprints
    from routes.patient_routes import patient_bp
    from routes.infusion_routes import infusion_bp
    from routes.bleed_routes import bleed_bp
    from routes.lab_routes import lab_bp

    app.register_blueprint(patient_bp, url_prefix="/patients")
    app.register_blueprint(infusion_bp, url_prefix="/infusions")
    app.register_blueprint(bleed_bp, url_prefix="/bleeds")
    app.register_blueprint(lab_bp, url_prefix="/labs")

    @app.route("/")
    def home():
        return "Hemophilia Care App is running!"

    return app


if __name__ == "__main__":
    app = create_app()
    with app.app_context():
        db.create_all()
    # Run on port 5001 to avoid AirPlay conflict
    app.run(debug=True, port=5001)

