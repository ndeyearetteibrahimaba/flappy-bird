import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "flappy.db")


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    c = conn.cursor()
    c.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS profiles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER UNIQUE NOT NULL,
            coins INTEGER DEFAULT 0,
            diamonds INTEGER DEFAULT 0,
            best_score INTEGER DEFAULT 0,
            total_games INTEGER DEFAULT 0,
            achievements TEXT DEFAULT '[]',
            FOREIGN KEY (user_id) REFERENCES users(id)
        );
        CREATE TABLE IF NOT EXISTS challenges (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            challenge_key TEXT NOT NULL,
            completed INTEGER DEFAULT 0,
            progress INTEGER DEFAULT 0,
            FOREIGN KEY (user_id) REFERENCES users(id),
            UNIQUE(user_id, challenge_key)
        );
        CREATE TABLE IF NOT EXISTS shop_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            item_type TEXT NOT NULL,
            price_coins INTEGER DEFAULT 0,
            price_diamonds INTEGER DEFAULT 0,
            description TEXT
        );
        CREATE TABLE IF NOT EXISTS purchases (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            item_id INTEGER NOT NULL,
            purchased_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id),
            FOREIGN KEY (item_id) REFERENCES shop_items(id),
            UNIQUE(user_id, item_id)
        );
    """)
    c.execute("SELECT COUNT(*) FROM shop_items")
    if c.fetchone()[0] == 0:
        items = [
            ("Red Bird", "skin", 100, 0, "A fiery red bird skin"),
            ("Blue Bird", "skin", 150, 0, "A cool blue bird skin"),
            ("Golden Bird", "skin", 0, 5, "Shiny golden bird skin"),
            ("Night Theme", "theme", 200, 0, "Dark night sky theme"),
            ("Space Theme", "theme", 0, 10, "Outer space theme"),
            ("Double Coins", "bonus", 300, 0, "Double coins for 5 games"),
            ("Shield Pack", "bonus", 0, 3, "3 shield power-ups"),
        ]
        c.executemany(
            "INSERT INTO shop_items (name, item_type, price_coins, price_diamonds, description) VALUES (?,?,?,?,?)",
            items,
        )
    conn.commit()
    conn.close()
