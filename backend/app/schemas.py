"""Request and response models (the API contract).

Pydantic checks every request automatically. If the app sends something
wrong (missing field, value out of range), FastAPI answers with a clear
422 error instead of crashing.

Scale used everywhere in Auvira:
    valence 0.0 (very negative) ... 1.0 (very positive)
    arousal 0.0 (very calm)     ... 1.0 (very energetic)
"""
from enum import Enum
from typing import List

from pydantic import BaseModel, Field, field_validator


# ---------- Mood analysis ----------

class MoodRequest(BaseModel):
    text: str = Field(..., max_length=500, description="What the user wrote in the mood check-in.")

    @field_validator("text")
    @classmethod
    def text_must_have_words(cls, value: str) -> str:
        cleaned = value.strip()
        if len(cleaned) < 3:
            raise ValueError("Please write at least a few words.")
        return cleaned


class EmotionScore(BaseModel):
    label: str = Field(..., description="Emotion name, e.g. 'nervousness'.")
    score: float = Field(..., ge=0, le=1)


class MoodResponse(BaseModel):
    mood: str = Field(..., description="Display name shown in the app, e.g. 'Anxious'.")
    emotions: List[EmotionScore] = Field(..., description="Top emotions, highest score first.")
    valence: float = Field(..., ge=0, le=1)
    arousal: float = Field(..., ge=0, le=1)


# ---------- Playlist ----------

class Activity(str, Enum):
    sleep = "sleep"
    study = "study"
    relax = "relax"


class PlaylistRequest(BaseModel):
    valence: float = Field(..., ge=0, le=1, description="User's current valence.")
    arousal: float = Field(..., ge=0, le=1, description="User's current arousal.")
    activity: Activity
    hour: int = Field(..., ge=0, le=23, description="User's local hour of the day (0-23).")


class TargetMood(BaseModel):
    label: str
    valence: float = Field(..., ge=0, le=1)
    arousal: float = Field(..., ge=0, le=1)


class Song(BaseModel):
    id: str
    title: str
    artist: str
    step: int = Field(..., ge=1, description="Position in the journey (1 = closest to the user's mood).")
    valence: float = Field(..., ge=0, le=1)
    arousal: float = Field(..., ge=0, le=1)


class PlaylistResponse(BaseModel):
    target: TargetMood
    songs: List[Song]


# ---------- Feedback ----------

class FeedbackAction(str, Enum):
    like = "like"
    dislike = "dislike"
    skip = "skip"
    complete = "complete"


class FeedbackRequest(BaseModel):
    song_id: str = Field(..., min_length=1)
    action: FeedbackAction


class FeedbackResponse(BaseModel):
    status: str
