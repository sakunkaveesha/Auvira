"""Mock data for the Step 0 skeleton.

These songs and emotion rules are placeholders. They let the Flutter app
be built and tested before the real models exist:
  - MOCK_SONGS     -> replaced by Jamendo songs labelled by the MER model (Lesson 9)
  - MOOD_RULES     -> replaced by the DistilBERT emotion model (Lessons 6-7)
Values use the Auvira scale: valence and arousal from 0.0 to 1.0.
"""

MOCK_SONGS = [
    {"id": "mock-01", "title": "Restless Hours", "artist": "Nova Lane", "valence": 0.30, "arousal": 0.72},
    {"id": "mock-02", "title": "Static Rain", "artist": "Grey Harbour", "valence": 0.28, "arousal": 0.60},
    {"id": "mock-03", "title": "Slow Static", "artist": "Hollow Pines", "valence": 0.38, "arousal": 0.55},
    {"id": "mock-04", "title": "Paper Lanterns", "artist": "Juniper Wake", "valence": 0.45, "arousal": 0.48},
    {"id": "mock-05", "title": "Evening Drift", "artist": "Mira Sol", "valence": 0.50, "arousal": 0.40},
    {"id": "mock-06", "title": "Low Tide Radio", "artist": "Sable and Co.", "valence": 0.55, "arousal": 0.33},
    {"id": "mock-07", "title": "Soft Landing", "artist": "Okun", "valence": 0.56, "arousal": 0.27},
    {"id": "mock-08", "title": "Deep Blue Lullaby", "artist": "Quiet Tides", "valence": 0.60, "arousal": 0.15},
    {"id": "mock-09", "title": "Morning Thread", "artist": "Lumen Fields", "valence": 0.70, "arousal": 0.45},
    {"id": "mock-10", "title": "Golden Steps", "artist": "Aster Road", "valence": 0.80, "arousal": 0.65},
    {"id": "mock-11", "title": "Grey Window", "artist": "Calder", "valence": 0.20, "arousal": 0.30},
    {"id": "mock-12", "title": "Night Bus Home", "artist": "Velvet Hours", "valence": 0.35, "arousal": 0.35},
    {"id": "mock-13", "title": "Warm Static", "artist": "Okun", "valence": 0.62, "arousal": 0.22},
    {"id": "mock-14", "title": "Focus Lines", "artist": "Lumen Fields", "valence": 0.58, "arousal": 0.42},
    {"id": "mock-15", "title": "Sunday Light", "artist": "Aster Road", "valence": 0.72, "arousal": 0.30},
]

# keywords -> (display mood, top emotions, valence, arousal)
MOOD_RULES = [
    (
        ("worry", "worried", "worrying", "anxious", "nervous", "exam", "exams", "stress", "stressed", "panic"),
        "Anxious",
        [("nervousness", 0.54), ("sadness", 0.24), ("disappointment", 0.12)],
        0.30, 0.70,
    ),
    (
        ("sad", "down", "lonely", "cry", "crying", "miss", "low", "empty"),
        "Sad",
        [("sadness", 0.61), ("grief", 0.15), ("disappointment", 0.11)],
        0.20, 0.30,
    ),
    (
        ("angry", "annoyed", "irritated", "mad", "frustrated"),
        "Annoyed",
        [("annoyance", 0.55), ("anger", 0.25), ("disapproval", 0.10)],
        0.25, 0.75,
    ),
    (
        ("happy", "great", "excited", "joy", "glad", "amazing"),
        "Joyful",
        [("joy", 0.60), ("excitement", 0.20), ("gratitude", 0.10)],
        0.85, 0.65,
    ),
]

NEUTRAL_RESULT = ("Neutral", [("neutral", 0.70), ("realization", 0.12), ("curiosity", 0.08)], 0.50, 0.45)
