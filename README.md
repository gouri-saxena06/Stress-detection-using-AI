# Steadier — Text-Based Stress Detector

A small AI project that reads a short journal / chat entry and estimates
how much stress-related language it contains, using a machine learning
text classifier (TF-IDF + Logistic Regression) served through a Flask
web app.

> This is a demo project trained on a synthetic dataset, not a clinical
> or diagnostic tool.

## How it works

1. **`generate_dataset.py`** builds `dataset.csv` — ~390 short labeled
   text examples (stressed vs. calm), created from templates + hand-written
   examples so the model sees varied phrasing.
2. **`train_model.py`** trains a `TfidfVectorizer` + `LogisticRegression`
   pipeline on that dataset and saves it to `model/stress_model.joblib`.
3. **`app.py`** is a Flask app that loads the saved model and exposes:
   - `GET /` — the web UI
   - `POST /api/analyze` — takes `{"text": "..."}` and returns a stress
     probability, a Low/Moderate/High level, and a list of stress-related
     words/phrases found (via `indicators.py`, a simple lexicon used only
     for explainability, not for the prediction itself).
4. The frontend (`templates/index.html`, `static/`) shows an animated
   gauge and highlights the detected indicator words.

## Setup

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. (Re)generate the dataset — optional, dataset.csv is already included
python3 generate_dataset.py

# 3. Train the model — optional, a trained model is already included
python3 train_model.py

# 4. Run the app
python3 app.py
```

Then open **http://127.0.0.1:5000** in your browser.

## Project structure

```
stress_detector/
├── app.py                 # Flask app + prediction endpoint
├── indicators.py           # Keyword-highlighting helper (explainability)
├── generate_dataset.py     # Builds the synthetic training dataset
├── train_model.py          # Trains and saves the ML model
├── dataset.csv             # Generated training data
├── requirements.txt
├── model/
│   └── stress_model.joblib # Trained scikit-learn pipeline
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── app.js
```

## Improving it further

- **Real data**: swap in a real labeled dataset (e.g. Reddit stress
  corpora, or your own journal entries) for better generalization —
  the synthetic data here is template-based, so it will be more
  confident on phrasing similar to its training templates.
- **Better model**: try a transformer-based classifier (e.g. a
  fine-tuned DistilBERT) for more nuanced language understanding.
- **Trend tracking**: store entries (locally, with consent) to chart
  stress level over time instead of a single-entry snapshot.
- **Multi-signal**: combine with the other data types you considered —
  typing speed/patterns, voice tone, or wearable heart-rate data — for
  a more robust detector.

## Disclaimer

This tool estimates stress from **language patterns only** and can be
wrong. It is not a substitute for professional mental health support.
If you're going through a difficult time, consider talking to a doctor,
therapist, or someone you trust.
