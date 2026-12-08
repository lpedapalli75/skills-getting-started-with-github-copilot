from src.app import activities


def test_unregister_removes_only_selected_participant(client, activity_name):
    url = f"/activities/{activity_name}/signup"
    email = "first+tag@example.com"

    response = client.delete(url, params={"email": email})

    assert response.status_code == 200
    assert activities[activity_name]["participants"] == ["second@example.com"]


def test_unregister_last_participant(client, activity_name):
    url = f"/activities/{activity_name}/signup"
    activities[activity_name]["participants"] = ["second@example.com"]

    response = client.delete(url, params={"email": "second@example.com"})

    assert response.status_code == 200
    assert activities[activity_name]["participants"] == []


def test_can_sign_up_after_unregistering(client, activity_name):
    url = f"/activities/{activity_name}/signup"
    email = "first+tag@example.com"
    removal = client.delete(url, params={"email": email})

    response = client.post(url, params={"email": email})

    assert removal.status_code == 200
    assert response.status_code == 200
    assert activities[activity_name]["participants"] == ["second@example.com", email]


def test_unregister_unknown_activity(client, activity_name):
    original_participants = activities[activity_name]["participants"].copy()

    response = client.delete(
        "/activities/Missing/signup", params={"email": "first+tag@example.com"}
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Activity not found"
    assert activities[activity_name]["participants"] == original_participants


def test_unregister_missing_participant(client, activity_name):
    url = f"/activities/{activity_name}/signup"
    original_participants = activities[activity_name]["participants"].copy()

    response = client.delete(url, params={"email": "missing@example.com"})

    assert response.status_code == 404
    assert response.json()["detail"] == "Student not signed up for this activity"
    assert activities[activity_name]["participants"] == original_participants
