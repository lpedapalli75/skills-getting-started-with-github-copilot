import unittest

from fastapi.testclient import TestClient

from src.app import activities, app


class UnregisterTests(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)
        self.activity = "Test Activity"
        activities[self.activity] = {
            "description": "Test",
            "schedule": "Test",
            "max_participants": 3,
            "participants": ["first+tag@example.com", "second@example.com"],
        }
        self.addCleanup(activities.pop, self.activity)

    def test_unregister_removes_only_selected_participant_and_allows_signup_again(self):
        url = f"/activities/{self.activity}/signup"
        email = "first+tag@example.com"
        response = self.client.delete(url, params={"email": email})

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            self.client.get("/activities").json()[self.activity]["participants"],
            ["second@example.com"],
        )
        self.assertEqual(
            self.client.delete(url, params={"email": "second@example.com"}).status_code, 200
        )
        self.assertEqual(self.client.get("/activities").json()[self.activity]["participants"], [])
        self.assertEqual(self.client.post(url, params={"email": email}).status_code, 200)

    def test_missing_activity_or_participant_returns_not_found(self):
        missing_activity = self.client.delete(
            "/activities/Missing/signup", params={"email": "first+tag@example.com"}
        )
        missing_participant = self.client.delete(
            f"/activities/{self.activity}/signup", params={"email": "missing@example.com"}
        )

        self.assertEqual(missing_activity.status_code, 404)
        self.assertEqual(missing_participant.status_code, 404)
        self.assertEqual(
            activities[self.activity]["participants"],
            ["first+tag@example.com", "second@example.com"],
        )


if __name__ == "__main__":
    unittest.main()
