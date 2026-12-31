"""Shows a buyer their points."""


def get_points(db, buyer_id):
    row = db.execute("SELECT points FROM balances WHERE buyer_id = ?", (buyer_id,)).fetchone()
    return {"buyer_id": buyer_id, "points": row[0] if row else 0}
