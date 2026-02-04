from flask import Blueprint, render_template, session, redirect, url_for, request
from app.db.database import get_db_connection
from app.models.booking import SEAT_LAYOUT, get_booked_seats

seats_bp = Blueprint("seats", __name__)


# -------------------------
# GET: SELECT SEATS PAGE
# -------------------------
@seats_bp.route("/show/<int:show_id>/seats")
def select_seats(show_id):
    if "user_id" not in session:
        return redirect(url_for("auth.login", next=request.path))

    conn = get_db_connection()

    show = conn.execute(
        """
        SELECT
            s.id,
            s.show_date,
            s.show_time,
            tm.id AS theatre_movie_id,
            m.title,
            t.name AS theatre_name
        FROM shows s
        JOIN theatre_movies tm ON s.theatre_movie_id = tm.id
        JOIN movies m ON tm.movie_id = m.id
        JOIN theatres t ON tm.theatre_id = t.id
        WHERE s.id = ?
        """,
        (show_id,)
    ).fetchone()

    booked_seats = get_booked_seats(show_id)

    conn.close()

    return render_template(
        "seats/index.html",
        show=show,
        seat_layout=SEAT_LAYOUT,
        booked_seats=booked_seats,
    )


# -------------------------
# POST: CONFIRM BOOKING
# -------------------------
@seats_bp.route("/show/<int:show_id>/book", methods=["POST"])
def confirm_booking(show_id):
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    selected_seats = request.form.get("seats")

    if not selected_seats:
        return redirect(url_for("seats.select_seats", show_id=show_id))

    conn = get_db_connection()

    cur = conn.execute(
        """
        INSERT INTO bookings (user_id, show_id, seats)
        VALUES (?, ?, ?)
        """,
        (
            session["user_id"],
            show_id,
            selected_seats,
        ),
    )

    booking_id = cur.lastrowid
    conn.commit()
    conn.close()

    # ✅ IMPORTANT: redirect to ticket page
    return redirect(url_for("tickets.ticket_page", booking_id=booking_id))
