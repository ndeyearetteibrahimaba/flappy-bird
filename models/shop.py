from database.database import get_connection


class Shop:
    def __init__(self, user_id):
        self.user_id = user_id

    def get_items(self):
        conn = get_connection()
        rows = conn.execute("SELECT * FROM shop_items").fetchall()
        items = []
        for row in rows:
            owned = conn.execute(
                "SELECT 1 FROM purchases WHERE user_id=? AND item_id=?",
                (self.user_id, row["id"]),
            ).fetchone()
            items.append({
                "id": row["id"],
                "name": row["name"],
                "item_type": row["item_type"],
                "price_coins": row["price_coins"],
                "price_diamonds": row["price_diamonds"],
                "description": row["description"],
                "owned": owned is not None,
            })
        conn.close()
        return items

    def purchase(self, item_id, profile):
        conn = get_connection()
        item = conn.execute("SELECT * FROM shop_items WHERE id=?", (item_id,)).fetchone()
        conn.close()
        if not item:
            return False, "Item not found"
        owned = conn.execute if False else None

        conn = get_connection()
        owned_check = conn.execute(
            "SELECT 1 FROM purchases WHERE user_id=? AND item_id=?",
            (self.user_id, item_id),
        ).fetchone()
        conn.close()
        if owned_check:
            return False, "Already owned"

        if item["price_diamonds"] > 0:
            if not profile.spend_diamonds(item["price_diamonds"]):
                return False, "Not enough diamonds"
        elif item["price_coins"] > 0:
            if not profile.spend_coins(item["price_coins"]):
                return False, "Not enough coins"

        conn = get_connection()
        conn.execute(
            "INSERT INTO purchases (user_id, item_id) VALUES (?,?)",
            (self.user_id, item_id),
        )
        conn.commit()
        conn.close()
        return True, "Purchased!"

    def get_owned_skins(self):
        conn = get_connection()
        rows = conn.execute(
            """SELECT si.name FROM shop_items si
               JOIN purchases p ON p.item_id=si.id
               WHERE p.user_id=? AND si.item_type='skin'""",
            (self.user_id,),
        ).fetchall()
        conn.close()
        return [r["name"] for r in rows]

    def get_owned_themes(self):
        conn = get_connection()
        rows = conn.execute(
            """SELECT si.name FROM shop_items si
               JOIN purchases p ON p.item_id=si.id
               WHERE p.user_id=? AND si.item_type='theme'""",
            (self.user_id,),
        ).fetchall()
        conn.close()
        return [r["name"] for r in rows]
