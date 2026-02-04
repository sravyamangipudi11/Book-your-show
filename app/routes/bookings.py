from flask import Blueprint, render_template, session, redirect, url_for, request
from app.db.database import get_db_connection

bookings_bp = Blueprint("bookings", __name__)


# ----------------------------
# CREATE BOOKING (FROM SEATS)
# ----------------------------
@bookings_bp.route("/book/<int:show_id>", methods=["POST"])
def create_booking(show_id):
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    seats = request.form.get("seats")
    total_price = request.form.get("total_price")

    if not seats:
        return "No seats selected", 400

    conn = get_db_connection()

    cur = conn.execute(
        """
        INSERT INTO bookings (user_id, show_id, seats, total_price)
        VALUES (?, ?, ?, ?)
        """,
        (session["user_id"], show_id, seats, total_price)
    )

    booking_id = cur.lastrowid
    conn.commit()
    conn.close()

    return redirect(url_for("tickets.ticket_page", booking_id=booking_id))


# ----------------------------
# MY BOOKINGS PAGE
# ----------------------------
@bookings_bp.route("/my-bookings")
def my_bookings():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    conn = get_db_connection()

    bookings = conn.execute(
        """
        SELECT
            b.id,
            b.seats,
            b.total_price,
            m.title AS movie_title,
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
        WHERE b.user_id = ?
        ORDER BY b.id DESC
        """,
        (session["user_id"],)
    ).fetchall()

    conn.close()

    return render_template("bookings/index.html", bookings=bookings)


# ----------------------------
# CANCEL BOOKING
# ----------------------------
@bookings_bp.route("/booking/<int:booking_id>/cancel", methods=["POST"])
def cancel_booking(booking_id):
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    conn = get_db_connection()
    conn.execute(
        "DELETE FROM bookings WHERE id = ? AND user_id = ?",
        (booking_id, session["user_id"])
    )
    conn.commit()
    conn.close()

    return redirect(url_for("bookings.my_bookings"))
