import json
import sqlite3
import unittest
from pathlib import Path
from types import SimpleNamespace

from api import get_points
from worker import handle_next

ORDER = {"order_id": 1042, "buyer_id": 7, "total_cents": 3000}


class Queue:
    """Hands out a message until it is confirmed or parked."""

    def __init__(self, body):
        self.message = SimpleNamespace(id="m1", body=body, tries=0)
        self.parked = False
        self.crash_on_confirm = False

    def receive(self, wait_seconds):
        if self.message:
            self.message.tries += 1
        return self.message

    def confirm(self, message):
        if self.crash_on_confirm:
            self.crash_on_confirm = False
            raise SystemExit("process killed")
        self.message = None

    def park(self, message):
        self.parked, self.message = True, None


class WorkerTest(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        self.db.executescript(Path(__file__).with_name("schema.sql").read_text())

    def points(self):
        return get_points(self.db, 7)["points"]

    def test_a_paid_order_adds_points_once(self):
        queue = Queue(json.dumps(ORDER))
        handle_next(queue, self.db)
        handle_next(queue, self.db)
        self.assertEqual(self.points(), 30)

    def test_a_crash_before_confirming_adds_the_points_twice(self):
        queue = Queue(json.dumps(ORDER))
        queue.crash_on_confirm = True
        with self.assertRaises(SystemExit):
            handle_next(queue, self.db)
        handle_next(queue, self.db)
        self.assertEqual(self.points(), 60)

    def test_an_unreadable_message_is_parked_after_five_tries(self):
        queue = Queue("not json")
        with self.assertLogs("points", "ERROR"):
            for _ in range(6):
                handle_next(queue, self.db)
        self.assertTrue(queue.parked)
        self.assertEqual(self.points(), 0)


if __name__ == "__main__":
    unittest.main()
