import random

SHOW_DATES = ["2025-08-09", "2025-08-10", "2025-08-11"]
SHOW_TIMES = ["10:30 AM", "2:00 PM", "6:00 PM", "9:30 PM"]


def seed_all(conn):
    # -------------------------
    # CITIES
    # -------------------------
    cities = ["Hyderabad", "Visakhapatnam", "Bhubaneswar"]
    city_ids = {}

    for city in cities:
        cur = conn.execute(
            "INSERT INTO cities (name) VALUES (?)",
            (city,),
        )
        city_ids[city] = cur.lastrowid

    # -------------------------
    # THEATRES
    # -------------------------
    theatres_by_city = {
        "Hyderabad": [
            "AMB Cinemas",
            "PVR Superplex Inorbit Mall Cyberabad",
            "Sudarshan Theatre 35MM",
            "Forum Mall Theatre",
            "INOX GVK One",
        ],
        "Visakhapatnam": [
            "INOX Chitralayaa Mall",
            "INOX CMR Central Maddilapalem",
            "INOX Varun",
            "Melody Theatre",
            "Jagadamba Cinema Theatre",
            "Sangam Sarat Theatre",
        ],
        "Bhubaneswar": [
            "STUTEE Cineplex",
            "Cinepolis Nexus Mall",
            "PVR Utkal Galleria",
            "INOX BMC Bhawani Mall",
            "INOX DN Regalia",
        ],
    }

    theatre_ids = {}

    for city, theatres in theatres_by_city.items():
        for theatre in theatres:
            cur = conn.execute(
                "INSERT INTO theatres (city_id, name) VALUES (?, ?)",
                (city_ids[city], theatre),
            )
            theatre_ids[theatre] = cur.lastrowid

    # -------------------------
    # MOVIES
    # -------------------------
    movies = [
        ("Kantara Chapter 1", "Kannada", 160, "kantara.png", 0),
        ("Chhaava", "Hindi", 150, "chhaava.png", 0),
        ("Dhurandhar", "Hindi", 145, "dhurandhar.png", 0),
        ("Saiyaara", "Hindi", 140, "saiyaara.png", 0),
        ("Mahavatar Narasimha", "Telugu", 155, "mahavatar_narasimha.png", 0),
        ("War 2", "Telugu", 165, "war2.png", 0),
        ("Lokah: Chapter 1 - Chandra", "Telugu", 150, "lokah.png", 0),
        ("Sitaare Zameen Par", "Hindi", 150, "sitaare_zameen_par.png", 0),
        ("Dragon", "Telugu/Tamil", 155, "dragon.png", 0),
        ("Coolie", "Telugu", 145, "coolie.png", 0),
        ("Mirai", "Telugu", 150, "mirai.png", 0),
        ("Sankranthiki Vasthunam", "Telugu", 155, "sankranthiki_vasthunam.png", 0),
        ("The Girlfriend", "Telugu", 145, "the_girlfriend.png", 0),
        ("Little Hearts", "Telugu", 140, "little_hearts.png", 0),
        ("They Call Him OG", "Telugu", 150, "they_call_him_og.png", 0),
        ("K-Ramp", "Telugu", 145, "kramp.png", 0),
        ("Andhra King Taluka", "Telugu", 150, "andhra_king_taluka.png", 0),
        ("Dude", "Tamil", 145, "dude.png", 0),

        # Upcoming
        ("Goodachari 2", "Telugu", 0, "goodachari2.png", 1),
        ("Dacoit: A Love Story", "Telugu", 0, "dacoit.png", 1),
        ("The Paradise", "Telugu", 0, "the_paradise.png", 1),
        ("Varanasi", "Telugu", 0, "varanasi.png", 1),
        ("RajaSaab", "Telugu", 0, "rajasaab.png", 1),
    ]

    movie_ids = {}
    for movie in movies:
        cur = conn.execute(
            """
            INSERT INTO movies (title, language, duration, poster, is_upcoming)
            VALUES (?, ?, ?, ?, ?)
            """,
            movie,
        )
        movie_ids[movie[0]] = cur.lastrowid

    # -------------------------
    # THEATRE ↔ MOVIE MAPPING
    # -------------------------
    released_movies = [m[0] for m in movies if m[4] == 0]
    theatre_movie_ids = []

    for theatre in theatre_ids:
        selected_movies = random.sample(released_movies, k=4)
        for movie_title in selected_movies:
            cur = conn.execute(
                """
                INSERT INTO theatre_movies (theatre_id, movie_id)
                VALUES (?, ?)
                """,
                (theatre_ids[theatre], movie_ids[movie_title]),
            )
            theatre_movie_ids.append(cur.lastrowid)

    # -------------------------
    # SHOWS
    # -------------------------
    for tm_id in theatre_movie_ids:
        for date in SHOW_DATES:
            for time in SHOW_TIMES:
                conn.execute(
                    """
                    INSERT INTO shows (theatre_movie_id, show_date, show_time)
                    VALUES (?, ?, ?)
                    """,
                    (tm_id, date, time),
                )

    print("🌱 Database seeded successfully")
