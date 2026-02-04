from flask import Blueprint, render_template, session
from app.db.database import get_db_connection

theatre_movies_bp = Blueprint("theatre_movies", __name__)


@theatre_movies_bp.route("/theatres/<int:theatre_id>/movies")
def list_movies(theatre_id):
    conn = get_db_connection()

    theatre = conn.execute(
        """
        SELECT id, name, city_id
        FROM theatres
        WHERE id = ?
        """,
        (theatre_id,)
    ).fetchone()

    # 🔥 CRITICAL FIX: tm.id AS theatre_movie_id
    released_movies = conn.execute(
        """
        SELECT
            tm.id AS theatre_movie_id,
            m.id AS movie_id,
            m.title,
            m.language,
            m.duration,
            m.poster
        FROM theatre_movies tm
        JOIN movies m ON tm.movie_id = m.id
        WHERE tm.theatre_id = ?
          AND m.is_upcoming = 0
        ORDER BY m.title
        """,
        (theatre_id,)
    ).fetchall()

    upcoming_movies = conn.execute(
        """
        SELECT
            m.id,
            m.title,
            m.poster,
            COUNT(umi.id) AS interest_count
        FROM movies m
        LEFT JOIN upcoming_movie_interest umi
            ON m.id = umi.movie_id
        WHERE m.is_upcoming = 1
        GROUP BY m.id
        ORDER BY m.title
        """
    ).fetchall()

    conn.close()

    return render_template(
        "theatre_movies/index.html",
        theatre=theatre,
        released_movies=released_movies,
        upcoming_movies=upcoming_movies,
        logged_in=("user_id" in session)
    )
