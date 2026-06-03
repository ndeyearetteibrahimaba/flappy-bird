import bcrypt
from database.database import get_connection


class User:
    def __init__(self, id, username, email, password_hash):
        self.id = id
        self.username = username
        self.email = email
        self.password_hash = password_hash

    @staticmethod
    def register(username, email, password):
        pw_hash = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
        conn = get_connection()
        try:
            conn.execute(
                "INSERT INTO users (username, email, password_hash) VALUES (?,?,?)",
                (username, email, pw_hash),
            )
            user_id = conn.execute("SELECT last_insert_rowid()").fetchone()[0]
            conn.execute(
                "INSERT INTO profiles (user_id) VALUES (?)", (user_id,)
            )
            conn.commit()
            return User(user_id, username, email, pw_hash)
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()

    @staticmethod
    def login(username, password):
        conn = get_connection()
        row = conn.execute(
            "SELECT * FROM users WHERE username=?", (username,)
        ).fetchone()
        conn.close()
        if row and bcrypt.checkpw(password.encode(), row["password_hash"].encode()):
            return User(row["id"], row["username"], row["email"], row["password_hash"])
        return None
