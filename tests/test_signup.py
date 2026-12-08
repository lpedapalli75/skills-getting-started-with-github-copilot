from src.app import activities


def test_signup_adds_participant(client, activity_name):
    url = f"/activities/{activity_name}/signup"
    email = "new+student@example.com"

    response = client.post(url, params={"email": email})

    assert response.status_code == 200
    assert response.json()["message"] == f"Signed up {email} for {activity_name}"
    assert activities[activity_name]["participants"] == [
        "first+tag@example.com",
        "second@example.com",
        email,
    ]


def test_signup_rejects_duplicate(client, activity_name):
    url = f"/activities/{activity_name}/signup"
    original_participants = activities[activity_name]["participants"].copy()

    response = client.post(url, params={"email": "first+tag@example.com"})

    assert response.status_code == 400
    assert response.json()["detail"] == "Student already signed up for this activity"
    assert activities[activity_name]["participants"] == original_participants


def test_signup_rejects_full_activity(client, activity_name):
    url = f"/activities/{activity_name}/signup"
    activities[activity_name]["participants"].append("third@example.com")
    original_participants = activities[activity_name]["participants"].copy()

    response = client.post(url, params={"email": "new@example.com"})

    assert response.status_code == 400
    assert response.json()["detail"] == "Activity is full"
    assert activities[activity_name]["participants"] == original_participants


def test_signup_rejects_unknown_activity(client, activity_name):
    original_participants = activities[activity_name]["participants"].copy()

    response = client.post("/activities/Missing/signup", params={"email": "new@example.com"})

    assert response.status_code == 404
    assert response.json()["detail"] == "Activity not found"
    assert activities[activity_name]["participants"] == original_participants


def test_signup_requires_email(client, activity_name):
    url = f"/activities/{activity_name}/signup"
    original_participants = activities[activity_name]["participants"].copy()

    response = client.post(url)

    assert response.status_code == 422
    assert activities[activity_name]["participants"] == original_participants
