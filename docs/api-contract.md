# Auvira API contract (v1)

Base URL (local): `http://127.0.0.1:8000`
From the Android emulator, use `http://10.0.2.2:8000` (the emulator's name for your computer).

**Scale used everywhere:** valence 0.0 (very negative) to 1.0 (very positive);
arousal 0.0 (very calm) to 1.0 (very energetic).

Invalid requests return **422** with a message explaining which field is wrong.

---

## GET /health

Checks that the server is running.

```json
{ "status": "ok", "version": "0.1.0", "mode": "mock" }
```

## POST /api/v1/mood/analyze

Reads the emotion in the user's check-in text.

Request
```json
{ "text": "Exams start next week and I can't stop worrying." }
```
Rules: 3 to 500 characters after trimming spaces.

Response
```json
{
  "mood": "Anxious",
  "emotions": [
    { "label": "nervousness", "score": 0.54 },
    { "label": "sadness", "score": 0.24 },
    { "label": "disappointment", "score": 0.12 }
  ],
  "valence": 0.30,
  "arousal": 0.70
}
```

## POST /api/v1/playlist

Builds a 5-song journey from the user's mood to the target mood.

Request
```json
{ "valence": 0.30, "arousal": 0.70, "activity": "sleep", "hour": 23 }
```
Rules: `activity` is `sleep`, `study` or `relax`; `hour` is 0 to 23.

Response
```json
{
  "target": { "label": "Very calm", "valence": 0.60, "arousal": 0.10 },
  "songs": [
    { "id": "mock-01", "title": "Restless Hours", "artist": "Nova Lane", "step": 1, "valence": 0.30, "arousal": 0.72 }
  ]
}
```
(`songs` always has 5 items, steps 1 to 5.)

## POST /api/v1/feedback

Records the user's reaction to a song.

Request
```json
{ "song_id": "mock-05", "action": "like" }
```
Rules: `action` is `like`, `dislike`, `skip` or `complete`.

Response
```json
{ "status": "recorded" }
```

---

### Planned changes
- All endpoints will require a Firebase ID token (`Authorization: Bearer <token>`).
- `/mood/analyze` will use the DistilBERT model (Step 2).
- `/playlist` will use the labelled Jamendo catalogue, personalisation and the
  random-calm baseline mode for the user evaluation (Steps 3-4). Songs will include `audio_url`,
  `image_url` and licence/attribution fields.
