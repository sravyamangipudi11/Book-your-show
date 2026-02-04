-- USERS
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL
);

-- CITIES
CREATE TABLE IF NOT EXISTS cities (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL
);

-- THEATRES
CREATE TABLE IF NOT EXISTS theatres (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    city_id INTEGER,
    name TEXT NOT NULL,
    FOREIGN KEY (city_id) REFERENCES cities(id)
);

-- MOVIES
CREATE TABLE IF NOT EXISTS movies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    language TEXT,
    duration INTEGER,
    poster TEXT,
    is_upcoming INTEGER DEFAULT 0
);

-- THEATRE ↔ MOVIE
CREATE TABLE IF NOT EXISTS theatre_movies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    theatre_id INTEGER,
    movie_id INTEGER,
    FOREIGN KEY (theatre_id) REFERENCES theatres(id),
    FOREIGN KEY (movie_id) REFERENCES movies(id)
);

-- SHOWS
CREATE TABLE IF NOT EXISTS shows (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    theatre_movie_id INTEGER,
    show_date TEXT,
    show_time TEXT,
    FOREIGN KEY (theatre_movie_id) REFERENCES theatre_movies(id)
);

-- BOOKINGS (🔥 UPDATED)
CREATE TABLE IF NOT EXISTS bookings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    show_id INTEGER,
    seats TEXT,
    total_price INTEGER,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (show_id) REFERENCES shows(id)
);

-- UPCOMING MOVIE INTEREST
CREATE TABLE IF NOT EXISTS upcoming_movie_interest (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    movie_id INTEGER,
    user_id INTEGER
);
