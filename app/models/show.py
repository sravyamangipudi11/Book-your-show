from app.db.database import get_db_connection


def create_default_shows(movie_id):
    conn = get_db_connection()

    shows = [
        (movie_id, "2025-01-12", "10:30 AM"),
        (movie_id, "2025-01-12", "2:30 PM"),
        (movie_id, "2025-01-12", "6:30 PM"),
        (movie_id, "2025-01-13", "10:30 AM"),
        (movie_id, "2025-01-13", "6:30 PM"),
    ]

    conn.executemany(
        "INSERT INTO shows (movie_id, show_date, show_time) VALUES (?, ?, ?)",
        shows,
    )
    conn.commit()
    conn.close()


def get_shows_for_movie(movie_id):
    conn = get_db_connection()
    shows = conn.execute(
        "SELECT * FROM shows WHERE movie_id = ? ORDER BY show_date, show_time",
        (movie_id,),
    ).fetchall()
    conn.close()
    return shows
