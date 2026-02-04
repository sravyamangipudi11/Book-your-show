from flask import Blueprint, render_template
from app.models.movie import get_all_movies

movies_bp = Blueprint("movies", __name__)


@movies_bp.route("/movies")
def movies():
    movies = get_all_movies()
    return render_template("movies/movies.html", movies=movies)
