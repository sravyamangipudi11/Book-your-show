from flask import Blueprint, render_template, request, redirect, url_for, session
from app.db.database import get_db_connection

auth_bp = Blueprint("auth", __name__)


# -------------------------
# LOGIN
# -------------------------
@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    error = None
    next_url = request.args.get("next")

    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        conn = get_db_connection()
        user = conn.execute(
            "SELECT * FROM users WHERE email = ? AND password = ?",
            (email, password),
        ).fetchone()
        conn.close()

        if user:
            session["user_id"] = user["id"]
            session["user_name"] = user["name"]

            # ✅ Redirect back to intended page OR cities
            return redirect(next_url or url_for("cities.list_cities"))

        else:
            error = "Invalid email or password"

    return render_template("auth/login.html", error=error)


# -------------------------
# SIGNUP
# -------------------------
@auth_bp.route("/signup", methods=["GET", "POST"])
def signup():
    error = None

    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]

        conn = get_db_connection()

        existing = conn.execute(
            "SELECT id FROM users WHERE email = ?",
            (email,),
        ).fetchone()

        if existing:
            error = "Email already registered"
        else:
            cur = conn.execute(
                """
                INSERT INTO users (name, email, password)
                VALUES (?, ?, ?)
                """,
                (name, email, password),
            )
            conn.commit()

            session["user_id"] = cur.lastrowid
            session["user_name"] = name

            conn.close()

            # ✅ Signup always goes to cities
            return redirect(url_for("cities.list_cities"))

        conn.close()

    return render_template("auth/signup.html", error=error)


# -------------------------
# LOGOUT
# -------------------------
@auth_bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("cities.list_cities"))
