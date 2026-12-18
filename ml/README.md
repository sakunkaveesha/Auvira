# ml/

Google Colab notebooks for training and evaluating the models.

| Notebook | Roadmap step | Purpose | Status |
|---|---|---|---|
| `01_deam_explore.ipynb` | Step 1 | Load DEAM and explore valence/arousal | Done |
| `02_audio_features.ipynb` | Step 1 | Extract audio features with librosa | Done |
| `03_mer_models.ipynb` | Step 1 | Compare music emotion models with cross-validation | Done |
| `04_mer_tuning.ipynb` | Step 1 | Tune the selected models, evaluate on the held-out test set and export them | Done |
| `05_text_explore.ipynb` | Step 2 | Explore GoEmotions, map emotions to valence/arousal and train a baseline | Done |
| `06_text_model.ipynb` | Step 2 | Fine-tune DistilBERT, evaluate it on the test set and export it | Done |
| `07_jamendo_catalogue.ipynb` | Step 3 | Collect Jamendo tracks, label them with the music emotion model and validate the labels | Done |

Notebooks 01–04 form the music emotion recognition (MER) pipeline, numbered "Step 1 of 4" to "Step 4 of 4" inside
the notebooks. Notebooks 05–06 form the text emotion pipeline ("Step 1 of 2" and "Step 2 of 2").
Notebook 07 builds the labelled music catalogue (Step 3).

Datasets and trained model files are **not** committed (see `.gitignore`).
They stay in Google Drive.
