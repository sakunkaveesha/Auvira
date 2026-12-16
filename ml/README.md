# ml/

Google Colab notebooks for training and evaluating the models.

| Notebook | Roadmap step | Purpose | Status |
|---|---|---|---|
| `01_deam_explore.ipynb` | Step 1 | Load DEAM and explore valence/arousal | Done |
| `02_audio_features.ipynb` | Step 1 | Extract audio features with librosa | Done |
| `03_mer_models.ipynb` | Step 1 | Compare music emotion models with cross-validation | In progress |
| `04_mer_tuning.ipynb` | Step 1 | Tune the selected models, evaluate on the held-out test set and export them | Planned |
| `05_goemotions.ipynb` | Step 2 | Fine-tune DistilBERT and map emotions to valence/arousal | Planned |

Notebooks 01–04 form the music emotion recognition (MER) pipeline, numbered "Step 1 of 4" to "Step 4 of 4" inside
the notebooks.

Datasets and trained model files are **not** committed (see `.gitignore`).
They stay in Google Drive.
