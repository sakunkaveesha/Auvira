"""Mood analysis endpoint: text in, mood out."""
from fastapi import APIRouter

from app.schemas import MoodRequest, MoodResponse
from app.services.mood_service import analyze_text

router = APIRouter(tags=["mood"])


@router.post("/mood/analyze", response_model=MoodResponse)
def analyze_mood(request: MoodRequest) -> MoodResponse:
    """Read the emotion in the user's check-in text."""
    return analyze_text(request.text)
