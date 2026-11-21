# ==============================================================================
# Program: test_data_integrity.py
# Programmer: Ethan-da-Tech-Wizard
# Last Modified: November 21, 2026
# Purpose: Validates JSON dataset schema and SQLite database table structures
#          for sports analytics and ETL pipelines in stats-lab.
# ==============================================================================

import json
import sqlite3
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class TestDataIntegrity(unittest.TestCase):
    """Integrity checks for raw sports datasets and SQLite databases."""

    def test_raw_matches_json_structure(self):
        """Verifies raw_matches.json schema, metadata, and data array."""
        json_path = ROOT / "raw_matches.json"
        self.assertTrue(json_path.exists(), "raw_matches.json must exist")

        with open(json_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        self.assertIn("data", data)
        self.assertIn("meta", data)
        self.assertIsInstance(data["data"], list)
        self.assertGreater(len(data["data"]), 0)

    def test_sqlite_db_schema(self):
        """Verifies stats.db exists and contains mlb_matches table."""
        db_path = ROOT / "stats.db"
        self.assertTrue(db_path.exists(), "stats.db must exist")

        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = [row[0] for row in cursor.fetchall()]
        conn.close()

        self.assertIn("mlb_matches", tables)


if __name__ == "__main__":
    unittest.main()
