# Auvira

**Context-Aware Music Recommendation System for Personalized Mood Support**

Auvira reads how the user feels from a short text check-in, considers their
activity (sleep, study, relax) and the time of day, and builds a short
playlist that starts close to their current mood and moves step by step
towards a calmer target mood (the iso-principle). Likes, dislikes and skips
personalise future playlists.

PUSL3190 Computing Project · Sakun Arachchi (10965445) · Supervisor: Ms. Thisarani Wickramasinghe

## Repository structure

| Folder | Contents |
|---|---|
| `backend/` | Python FastAPI service: mood analysis, playlist engine, feedback |
| `mobile/` | Flutter app (added in Lesson 0.2) |
| `ml/` | Model training notebooks (Google Colab): DEAM music emotion model, GoEmotions text model |
| `docs/` | API contract, weekly log, design notes |

## Technology

Flutter (Dart) · Python FastAPI · Firebase (Firestore, Authentication) ·
scikit-learn · PyTorch · Hugging Face Transformers (DistilBERT) · librosa ·
DEAM · GoEmotions · Jamendo API

## Run the backend (Windows)

Requires Python 3.11 or newer.

```powershell
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs to try the API. Run the tests with `pytest -v`.

## Status

- [x] Step 0.1 Backend skeleton with mock data and tests
- [ ] Step 0.2 Flutter skeleton with Firebase login
- [ ] Step 0.3 App connected to the backend
- [ ] Step 1 Music emotion model (DEAM)
- [ ] Step 2 Text emotion model (GoEmotions)
- [ ] Step 3 Jamendo catalogue and labelling
- [ ] Step 4 Playlist engine and personalisation
- [ ] Step 5 Real models connected, testing, CI
