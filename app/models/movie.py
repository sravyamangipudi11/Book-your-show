from app.db.database import get_db_connection


def seed_movies():
    conn = get_db_connection()

    movies = [
        # Released movies
        ("Kantara Chapter 1", "Kannada", 150, "kantara.png", 0),
        ("Chhaava", "Hindi", 160, "chhaava.png", 0),
        ("Dhurandhar", "Hindi", 155, "dhurandhar.png", 0),
        ("Saiyaara", "Hindi", 148, "saiyaara.png", 0),
        ("Mahavatar Narasimha", "Telugu", 165, "mahavatar_narasimha.png", 0),
        ("War 2", "Telugu", 170, "war2.png", 0),
        ("Lokah: Chapter 1 - Chandra", "Telugu", 158, "lokah.png", 0),
        ("Sitaare Zameen Par", "Hindi", 155, "sitaare_zameen_par.png", 0),
        ("Dragon", "Telugu/Tamil", 150, "dragon.png", 0),
        ("Coolie", "Telugu", 145, "coolie.png", 0),
        ("Mirai", "Telugu", 152, "mirai.png", 0),
        ("Sankranthiki Vasthunam", "Telugu", 150, "sankranthiki_vasthunam.png", 0),
        ("The Girlfriend", "Telugu", 148, "the_girlfriend.png", 0),
        ("Little Hearts", "Telugu", 140, "little_hearts.png", 0),
        ("They Call Him OG", "Telugu", 155, "they_call_him_og.png", 0),
        ("K-Ramp", "Telugu", 150, "kramp.png", 0),
        ("Andhra King Taluka", "Telugu", 152, "andhra_king_taluka.png", 0),
        ("Dude", "Tamil", 145, "dude.png", 0),

        # Upcoming movies
        ("Goodachari 2", "Telugu", 0, "goodachari2.png", 1),
        ("Dacoit: A Love Story", "Telugu", 0, "dacoit.png", 1),
        ("The Paradise", "Telugu", 0, "the_paradise.png", 1),
        ("Varanasi", "Telugu", 0, "varanasi.png", 1),
        ("Raja Saab", "Telugu", 0, "rajasaab.png", 1),
    ]

    conn.executemany(
        """
        INSERT INTO movies (title, language, duration, poster, is_upcoming)
        VALUES (?, ?, ?, ?, ?)
        """,
        movies
    )

    conn.commit()
    conn.close()
