"""Feedback endpoint: like / dislike / skip / complete.

Step 0 only confirms the feedback was received. Step 4 stores it and uses
it to personalise future playlists.
"""
from fastapi import APIRouter

from app.schemas import FeedbackRequest, FeedbackResponse

router = APIRouter(tags=["feedback"])


@router.post("/feedback", response_model=FeedbackResponse)
def record_feedback(request: FeedbackRequest) -> FeedbackResponse:
    """Receive the user's reaction to a song."""
    # TODO (Step 4): save to Firestore and update the user's taste profile.
    return FeedbackResponse(status="recorded")
