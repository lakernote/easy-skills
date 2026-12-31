"""Gives a buyer one point for every whole euro of a paid order."""
import json
import logging

MAX_TRIES = 5
log = logging.getLogger("points")


def add_points(db, order):
    points = order["total_cents"] // 100
    with db:
        db.execute(
            "INSERT INTO balances (buyer_id, points) VALUES (?, ?) "
            "ON CONFLICT (buyer_id) DO UPDATE SET points = points + excluded.points",
            (order["buyer_id"], points),
        )
    log.info("points added order=%s buyer=%s points=%s", order["order_id"], order["buyer_id"], points)


def handle_next(queue, db):
    message = queue.receive(wait_seconds=20)
    if message is None:
        return
    if message.tries > MAX_TRIES:
        queue.park(message)
        log.error("parked message=%s", message.id)
        return
    try:
        add_points(db, json.loads(message.body))
    except Exception:
        # Not confirmed, so the queue hands it out again after 30 seconds.
        log.exception("failed message=%s try=%s", message.id, message.tries)
        return
    queue.confirm(message)


def run(queue, db):
    while True:
        handle_next(queue, db)
