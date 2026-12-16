"""Playlist building (simple first version of the iso-principle).

Iso-principle: start with music that MATCHES the user's current mood, then
move step by step towards the TARGET mood.

How this version works:
  1. Pick a target mood from the activity (sleep / study / relax) and the hour.
  2. Draw a straight line in mood space from the user's mood to the target.
  3. Put 5 evenly spaced points on that line (step 1 = user's mood, step 5 = target).
  4. For each point, choose the closest song that is not already used.

Step 4 of the roadmap extends this with the real Jamendo catalogue,
personalisation from likes/skips, and the random-calm baseline mode used in
the user evaluation.
"""
from app.schemas import Activity, PlaylistResponse, Song, TargetMood
from app.services.mock_data import MOCK_SONGS

PLAYLIST_LENGTH = 5

# activity -> (label, target valence, target arousal)
ACTIVITY_TARGETS = {
    Activity.sleep: ("Very calm", 0.60, 0.15),
    Activity.study: ("Calm focus", 0.60, 0.40),
    Activity.relax: ("Relaxed", 0.65, 0.30),
}

LATE_NIGHT_HOURS = set(range(22, 24)) | set(range(0, 5))
LATE_NIGHT_AROUSAL_DROP = 0.05


def choose_target(activity: Activity, hour: int) -> TargetMood:
    label, valence, arousal = ACTIVITY_TARGETS[activity]
    if hour in LATE_NIGHT_HOURS:
        arousal = max(0.0, arousal - LATE_NIGHT_AROUSAL_DROP)
    return TargetMood(label=label, valence=valence, arousal=round(arousal, 2))


def build_playlist(valence: float, arousal: float, activity: Activity, hour: int) -> PlaylistResponse:
    target = choose_target(activity, hour)
    used_ids = set()
    songs = []

    for index in range(PLAYLIST_LENGTH):
        fraction = index / (PLAYLIST_LENGTH - 1)          # 0.0, 0.25, 0.5, 0.75, 1.0
        point_v = valence + (target.valence - valence) * fraction
        point_a = arousal + (target.arousal - arousal) * fraction

        candidates = [song for song in MOCK_SONGS if song["id"] not in used_ids]
        best = min(candidates, key=lambda song: _distance(song, point_v, point_a))

        used_ids.add(best["id"])
        songs.append(Song(step=index + 1, **best))

    return PlaylistResponse(target=target, songs=songs)


def _distance(song: dict, valence: float, arousal: float) -> float:
    """Squared Euclidean distance in valence-arousal space."""
    return (song["valence"] - valence) ** 2 + (song["arousal"] - arousal) ** 2
