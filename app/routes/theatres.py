from flask import Blueprint, render_template
from app.db.database import get_db_connection

theatres_bp = Blueprint("theatres", __name__)


@theatres_bp.route("/cities/<int:city_id>/theatres")
def list_theatres(city_id):
    conn = get_db_connection()

    city = conn.execute(
        "SELECT id, name FROM cities WHERE id = ?",
        (city_id,)
    ).fetchone()

    theatres = conn.execute(
        "SELECT id, name FROM theatres WHERE city_id = ? ORDER BY name",
        (city_id,)
    ).fetchall()

    conn.close()

    return render_template(
        "theatres/index.html",
        city=city,
        theatres=theatres
    )
