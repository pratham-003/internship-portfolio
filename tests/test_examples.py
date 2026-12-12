"""Run from the repository root with python -m unittest discover -s tests -v."""

import csv
from pathlib import Path
import runpy
import sqlite3
import unittest

ROOT = Path(__file__).resolve().parents[1]
TRAFFIC = ROOT / "network-traffic"
summarize = runpy.run_path(str(TRAFFIC / "summarize.py"))["summarize"]
inventory = runpy.run_path(str(ROOT / "inventory" / "demo.py"))


class TrafficTest(unittest.TestCase):
    def test_two_distinct_leaders(self):
        with (TRAFFIC / "frames.csv").open(encoding="utf-8", newline="") as src:
            result = summarize(csv.DictReader(src))
        self.assertEqual(result, [
            ("DNS", 12, 0.60, 1620, 0.162),
            ("TLS", 6, 0.30, 8200, 0.820),
            ("NTP", 2, 0.10, 180, 0.018),
        ])

    def test_duplicate_frame_id(self):
        row = {"frame_id": 7, "protocol": "TLS", "frame_bytes": 300}
        with self.assertRaisesRegex(ValueError, "duplicate"):
            summarize([row, row])

    def test_empty_file(self):
        with self.assertRaisesRegex(ValueError, "No frames"):
            summarize([])

    def test_invalid_frame_length(self):
        for amount in (0, -2, "wrong"):
            with self.subTest(amount=amount), self.assertRaises(ValueError):
                summarize([{"frame_id": 4, "protocol": "DNS", "frame_bytes": amount}])


class InventoryTest(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        inventory["populate"](self.db)

    def test_history_does_not_duplicate_a_copy(self):
        self.assertEqual(inventory["availability"](self.db), [
            ("Autumn Train", 2, 1, 1), ("Blue Hour", 1, 0, 1), ("Last Over", 3, 1, 2)
        ])

    def test_second_open_loan_is_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO loans VALUES (5, 101, 1, '2026-03-08', NULL)")

    def test_return_then_borrow_again(self):
        self.db.execute("UPDATE loans SET returned_on = '2026-03-08' WHERE loan_id = 2")
        self.assertIn(("Last Over", 3, 0, 3), inventory["availability"](self.db))
        self.db.execute("INSERT INTO loans VALUES (5, 101, 3, '2026-03-10', NULL)")
        self.assertIn(("Last Over", 3, 1, 2), inventory["availability"](self.db))

    def test_missing_customer_is_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO loans VALUES (5, 103, 99, '2026-03-09', NULL)")

    def test_title_with_zero_copies_stays_visible(self):
        self.db.execute("INSERT INTO titles VALUES (4, 'Practice Title')")
        self.assertIn(("Practice Title", 0, 0, 0), inventory["availability"](self.db))


if __name__ == "__main__":
    unittest.main()
