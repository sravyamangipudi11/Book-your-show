from flask import Blueprint, render_template
from app.db.database import get_db_connection

cities_bp = Blueprint("cities", __name__)


@cities_bp.route("/cities")
def list_cities():
    conn = get_db_connection()
    cities = conn.execute(
        "SELECT id, name FROM cities ORDER BY name"
    ).fetchall()
    conn.close()

    return render_template("cities/index.html", cities=cities)
