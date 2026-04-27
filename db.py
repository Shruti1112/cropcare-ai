import sqlite3, os

DB_NAME = "project.db"

def get_db():
    con = sqlite3.connect(DB_NAME, timeout=30)
    con.row_factory = sqlite3.Row
    return con


def init_db():
    con = get_db()
    cur = con.cursor()

    
    # ---- CREATE TABLES (safe) ----

    cur.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT UNIQUE,
        password TEXT,
        role TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS crops(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS languages(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS disease_info (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        crop TEXT,
        language TEXT,
        disease_name TEXT,
        symptoms TEXT,
        treatment TEXT,
        pesticides TEXT,
        source TEXT,
        UNIQUE (crop, language, disease_name)
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS predictions(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user TEXT,
        crop TEXT,
        language TEXT,
        disease_name TEXT,
        confidence REAL,
        image_path TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS reports(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user TEXT,
        file_name TEXT,
        file_path TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # ---- INSERT MASTER DATA (ONCE) ----

    crops = ["Tomato", "Potato", "Rice", "Wheat"]
    languages = ["English", "Hindi", "Marathi"]

    for c in crops:
        cur.execute("INSERT OR IGNORE INTO crops(name) VALUES (?)", (c,))

    for l in languages:
        cur.execute("INSERT OR IGNORE INTO languages(name) VALUES (?)", (l,))


    from werkzeug.security import generate_password_hash

    cur.execute("""
    INSERT OR IGNORE INTO users (name, email, password, role)
    VALUES (?, ?, ?, ?)
    """, (
        "Admin",
        "admin@gmail.com",
        generate_password_hash("admin123"),
        "admin"
    ))

    con.commit()
    con.close()
