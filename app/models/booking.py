from app.db.database import get_db_connection

SEAT_LAYOUT = {
    "A": 14,
    "B": 14,
    "C": 14,
    "D": 12,
    "E": 12,
    "F": 12,
    "G": 10,
    "H": 10,
}

SEAT_PRICES = {
    "A": 250,
    "B": 250,
    "C": 250,
    "D": 180,
    "E": 180,
    "F": 180,
    "G": 120,
    "H": 120,
}


def get_booked_seats(show_id):
    conn = get_db_connection()
    rows = conn.execute(
        "SELECT seats FROM bookings WHERE show_id = ?",
        (show_id,),
    ).fetchall()
    conn.close()

    booked = set()
    for row in rows:
        for seat in row["seats"].split(","):
            booked.add(seat.strip())
    return booked


def calculate_price(seats):
    total = 0
    for seat in seats:
        row = seat[0]
        total += SEAT_PRICES.get(row, 0)
    return total
