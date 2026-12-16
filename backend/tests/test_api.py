"""API tests for the Step 0 skeleton.

Run from the backend folder:   pytest -v
These tests cover normal cases and edge cases (blank text, out-of-range
values, unknown options) to confirm invalid input is rejected with a 422
response instead of causing a server error.
"""
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


# ---------- health ----------

def test_health_returns_ok():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


# ---------- mood ----------

def test_mood_detects_anxious_text():
    response = client.post(
        "/api/v1/mood/analyze",
        json={"text": "Exams start next week and I can't stop worrying."},
    )
    assert response.status_code == 200
    body = response.json()
    assert body["mood"] == "Anxious"
    scores = [emotion["score"] for emotion in body["emotions"]]
    assert scores == sorted(scores, reverse=True)
    assert 0 <= body["valence"] <= 1 and 0 <= body["arousal"] <= 1


def test_mood_unknown_text_is_neutral():
    response = client.post("/api/v1/mood/analyze", json={"text": "I had rice for lunch today."})
    assert response.status_code == 200
    assert response.json()["mood"] == "Neutral"


def test_mood_rejects_blank_text():
    response = client.post("/api/v1/mood/analyze", json={"text": "    "})
    assert response.status_code == 422


def test_mood_rejects_text_over_500_characters():
    response = client.post("/api/v1/mood/analyze", json={"text": "a" * 501})
    assert response.status_code == 422


# ---------- playlist ----------

def _playlist(valence=0.30, arousal=0.70, activity="sleep", hour=23):
    return client.post(
        "/api/v1/playlist",
        json={"valence": valence, "arousal": arousal, "activity": activity, "hour": hour},
    )


def test_playlist_has_five_unique_songs_in_order():
    response = _playlist()
    assert response.status_code == 200
    songs = response.json()["songs"]
    assert [song["step"] for song in songs] == [1, 2, 3, 4, 5]
    assert len({song["id"] for song in songs}) == 5


def test_playlist_moves_from_user_mood_towards_target():
    body = _playlist(valence=0.30, arousal=0.70, activity="sleep", hour=23).json()
    target = body["target"]
    first, last = body["songs"][0], body["songs"][-1]

    def distance(song, v, a):
        return (song["valence"] - v) ** 2 + (song["arousal"] - a) ** 2

    # the first song is closer to the user's mood, the last song is closer to the target
    assert distance(first, 0.30, 0.70) < distance(last, 0.30, 0.70)
    assert distance(last, target["valence"], target["arousal"]) < distance(first, target["valence"], target["arousal"])


def test_late_night_target_is_calmer():
    night = _playlist(activity="study", hour=23).json()["target"]
    day = _playlist(activity="study", hour=14).json()["target"]
    assert night["arousal"] < day["arousal"]


def test_playlist_rejects_invalid_hour():
    assert _playlist(hour=25).status_code == 422


def test_playlist_rejects_unknown_activity():
    assert _playlist(activity="party").status_code == 422


def test_playlist_rejects_valence_out_of_range():
    assert _playlist(valence=1.5).status_code == 422


# ---------- feedback ----------

def test_feedback_records_like():
    response = client.post("/api/v1/feedback", json={"song_id": "mock-05", "action": "like"})
    assert response.status_code == 200
    assert response.json()["status"] == "recorded"


def test_feedback_rejects_unknown_action():
    response = client.post("/api/v1/feedback", json={"song_id": "mock-05", "action": "love"})
    assert response.status_code == 422
