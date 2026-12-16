"""Playlist endpoint: current mood + context in, 5-song journey out."""
from fastapi import APIRouter

from app.schemas import PlaylistRequest, PlaylistResponse
from app.services.playlist_service import build_playlist

router = APIRouter(tags=["playlist"])


@router.post("/playlist", response_model=PlaylistResponse)
def create_playlist(request: PlaylistRequest) -> PlaylistResponse:
    """Build a playlist that starts at the user's mood and moves to the target mood."""
    return build_playlist(request.valence, request.arousal, request.activity, request.hour)
