from flask import Blueprint, render_template, session, redirect, url_for
from app.db.database import get_db_connection

tickets_bp = Blueprint("tickets", __name__)


@tickets_bp.route("/booking/<int:booking_id>/ticket")
def ticket_page(booking_id):
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    conn = get_db_connection()

    booking = conn.execute(
        """
        SELECT
            b.id,
            b.seats,
            b.total_price,
            m.title,
            m.poster,
            c.name AS city_name,
            t.name AS theatre_name,
            s.show_date,
            s.show_time
        FROM bookings b
        JOIN shows s ON b.show_id = s.id
        JOIN theatre_movies tm ON s.theatre_movie_id = tm.id
        JOIN movies m ON tm.movie_id = m.id
        JOIN theatres t ON tm.theatre_id = t.id
        JOIN cities c ON t.city_id = c.id
        WHERE b.id = ? AND b.user_id = ?
        """,
        (booking_id, session["user_id"])
    ).fetchone()

    conn.close()

    if not booking:
        return "Ticket not found", 404

    return render_template("tickets/index.html", booking=booking)
