from flask import Blueprint, render_template
from app.db.database import get_db_connection

shows_bp = Blueprint("shows", __name__)


@shows_bp.route("/movies/<int:theatre_movie_id>/shows")
def select_show(theatre_movie_id):
    conn = get_db_connection()

    movie = conn.execute(
        """
        SELECT
            m.id,
            m.title,
            m.poster,
            t.id AS theatre_id,
            t.name AS theatre_name
        FROM theatre_movies tm
        JOIN movies m ON tm.movie_id = m.id
        JOIN theatres t ON tm.theatre_id = t.id
        WHERE tm.id = ?
        """,
        (theatre_movie_id,)
    ).fetchone()

    shows = conn.execute(
        """
        SELECT id AS show_id, show_date, show_time
        FROM shows
        WHERE theatre_movie_id = ?
        ORDER BY show_date, show_time
        """,
        (theatre_movie_id,)
    ).fetchall()

    conn.close()

    shows_by_date = {}
    for s in shows:
        shows_by_date.setdefault(s["show_date"], []).append(s)

    return render_template(
        "shows/index.html",
        movie={
            "id": movie["id"],
            "title": movie["title"],
            "poster": movie["poster"]
        },
        theatre={
            "id": movie["theatre_id"],
            "name": movie["theatre_name"]
        },
        shows_by_date=shows_by_date
    )
