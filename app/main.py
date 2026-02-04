from flask import Flask, redirect
from app.db.database import init_db

# Blueprints
from app.routes.auth import auth_bp
from app.routes.cities import cities_bp
from app.routes.theatres import theatres_bp
from app.routes.theatre_movies import theatre_movies_bp
from app.routes.shows import shows_bp
from app.routes.seats import seats_bp
from app.routes.bookings import bookings_bp
from app.routes.tickets import tickets_bp

def create_app():
    app = Flask(__name__)
    app.secret_key = "book_your_show_secret_key"

    init_db()

    # Register blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(cities_bp)
    app.register_blueprint(theatres_bp)
    app.register_blueprint(theatre_movies_bp)
    app.register_blueprint(shows_bp)
    app.register_blueprint(seats_bp)
    app.register_blueprint(bookings_bp)
    app.register_blueprint(tickets_bp)

    # ✅ ROOT FIX
    @app.route("/")
    def root():
        return redirect("/cities")

    return app

app = create_app()
