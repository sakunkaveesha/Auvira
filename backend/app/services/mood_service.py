"""Mood analysis (mock version).

Step 0: simple keyword matching so the app has realistic answers.
Lessons 6-7: this function will call the fine-tuned DistilBERT model and
map its emotions to valence/arousal. The function signature stays the
same, so the API route and the Flutter app will not need to change.
"""
import re

from app.schemas import EmotionScore, MoodResponse
from app.services.mock_data import MOOD_RULES, NEUTRAL_RESULT


def analyze_text(text: str) -> MoodResponse:
    words = set(re.findall(r"[a-z']+", text.lower()))

    for keywords, mood, emotions, valence, arousal in MOOD_RULES:
        if words.intersection(keywords):
            return _build_response(mood, emotions, valence, arousal)

    return _build_response(*NEUTRAL_RESULT)


def _build_response(mood, emotions, valence, arousal) -> MoodResponse:
    ranked = sorted(emotions, key=lambda item: item[1], reverse=True)
    return MoodResponse(
        mood=mood,
        emotions=[EmotionScore(label=label, score=score) for label, score in ranked],
        valence=valence,
        arousal=arousal,
    )
