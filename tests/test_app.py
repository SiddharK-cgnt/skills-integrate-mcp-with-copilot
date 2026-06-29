import sys
import unittest
from pathlib import Path

from fastapi.testclient import TestClient

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from app import app


class ActivityApiTests(unittest.TestCase):
    def setUp(self) -> None:
        self.client = TestClient(app)

    def test_github_skills_activity_is_listed(self) -> None:
        response = self.client.get("/activities")

        self.assertEqual(response.status_code, 200)
        activities = response.json()
        self.assertIn("GitHub Skills", activities)


if __name__ == "__main__":
    unittest.main()
