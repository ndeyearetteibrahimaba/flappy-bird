from database.database import get_connection

CHALLENGE_DEFINITIONS = {
    "pipes_10": {
        "name": "First Steps",
        "description": "Pass 10 pipes",
        "target": 10,
        "reward_coins": 50,
        "reward_diamonds": 0,
    },
    "pipes_20": {
        "name": "Getting Good",
        "description": "Pass 20 pipes",
        "target": 20,
        "reward_coins": 100,
        "reward_diamonds": 1,
    },
    "score_50": {
        "name": "High Scorer",
        "description": "Reach 50 points",
        "target": 50,
        "reward_coins": 200,
        "reward_diamonds": 2,
    },
}


class Challenge:
    def __init__(self, user_id):
        self.user_id = user_id
        self.state = {}
        self._load()

    def _load(self):
        conn = get_connection()
        rows = conn.execute(
            "SELECT * FROM challenges WHERE user_id=?", (self.user_id,)
        ).fetchall()
        conn.close()
        for row in rows:
            self.state[row["challenge_key"]] = {
                "completed": bool(row["completed"]),
                "progress": row["progress"],
            }
        for key in CHALLENGE_DEFINITIONS:
            if key not in self.state:
                self.state[key] = {"completed": False, "progress": 0}

    def update_progress(self, key, value):
        if key not in self.state:
            return False
        if self.state[key]["completed"]:
            return False
        prev = self.state[key]["progress"]
        new_val = max(prev, value)
        self.state[key]["progress"] = new_val
        target = CHALLENGE_DEFINITIONS[key]["target"]
        newly_completed = new_val >= target
        if newly_completed:
            self.state[key]["completed"] = True
        self._save_key(key)
        return newly_completed

    def _save_key(self, key):
        conn = get_connection()
        conn.execute(
            """INSERT INTO challenges (user_id, challenge_key, completed, progress)
               VALUES (?,?,?,?)
               ON CONFLICT(user_id, challenge_key) DO UPDATE SET completed=excluded.completed, progress=excluded.progress""",
            (self.user_id, key, int(self.state[key]["completed"]), self.state[key]["progress"]),
        )
        conn.commit()
        conn.close()

    def get_all(self):
        result = []
        for key, defn in CHALLENGE_DEFINITIONS.items():
            result.append({
                "key": key,
                **defn,
                **self.state.get(key, {"completed": False, "progress": 0}),
            })
        return result
