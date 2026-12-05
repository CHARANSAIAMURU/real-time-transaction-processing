import unittest

from core import Ledger


class LedgerValidationTests(unittest.TestCase):
    def test_invalid_events_are_recorded_without_changing_totals(self):
        ledger = Ledger()
        try:
            invalid = [
                None, [], "event", 42, {},
                {"id": [], "account": "a", "cents": 1},
                {"id": "x", "account": {"name": "a"}, "cents": 1},
                {"id": " ", "account": "a", "cents": 1},
                {"id": "x", "account": " ", "cents": 1},
                {"id": "x", "account": "a", "cents": True},
                {"id": "x", "account": "a", "cents": 0},
                {"id": "x", "account": "a", "cents": 2**63},
            ]
            for event in invalid:
                with self.subTest(event=event):
                    self.assertEqual(ledger.ingest(event), "dead-letter")
            self.assertEqual(ledger.totals(), {})
            self.assertEqual(ledger.db.execute("SELECT COUNT(*) FROM dead").fetchone()[0], len(invalid))
            good = {"id": "valid", "account": "a", "cents": 100}
            self.assertEqual(ledger.ingest(good), "accepted")
            self.assertEqual(ledger.ingest(good), "duplicate")
            self.assertEqual(ledger.totals(), {"a": 100})
        finally:
            ledger.close()

    def test_maximum_single_sqlite_integer_is_accepted(self):
        ledger = Ledger()
        try:
            self.assertEqual(ledger.ingest({"id": "max", "account": "a", "cents": 2**63 - 1}), "accepted")
            self.assertEqual(ledger.totals(), {"a": 2**63 - 1})
        finally:
            ledger.close()
