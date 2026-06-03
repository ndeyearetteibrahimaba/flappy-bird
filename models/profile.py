import json
from database.database import get_connection


class Profile:
    def __init__(self, user_id):
        self.user_id = user_id
        self.coins = 0
        self.diamonds = 0
        self.best_score = 0
        self.total_games = 0
        self.achievements = []
        self.load()

    def load(self):
        conn = get_connection()
        row = conn.execute(
            "SELECT * FROM profiles WHERE user_id=?", (self.user_id,)
        ).fetchone()
        conn.close()
        if row:
            self.coins = row["coins"]
            self.diamonds = row["diamonds"]
            self.best_score = row["best_score"]
            self.total_games = row["total_games"]
            self.achievements = json.loads(row["achievements"])

    def save(self):
        conn = get_connection()
        conn.execute(
            """UPDATE profiles SET coins=?, diamonds=?, best_score=?, total_games=?, achievements=?
               WHERE user_id=?""",
            (self.coins, self.diamonds, self.best_score, self.total_games,
             json.dumps(self.achievements), self.user_id),
        )
        conn.commit()
        conn.close()

    def add_coins(self, amount):
        self.coins += amount
        self.save()

    def add_diamonds(self, amount):
        self.diamonds += amount
        self.save()

    def spend_coins(self, amount):
        if self.coins >= amount:
            self.coins -= amount
            self.save()
            return True
        return False

    def spend_diamonds(self, amount):
        if self.diamonds >= amount:
            self.diamonds -= amount
            self.save()
            return True
        return False

    def update_score(self, score):
        self.total_games += 1
        if score > self.best_score:
            self.best_score = score
        self.save()

    def unlock_achievement(self, key):
        if key not in self.achievements:
            self.achievements.append(key)
            self.save()
