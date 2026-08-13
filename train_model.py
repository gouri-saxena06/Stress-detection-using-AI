"""
Trains a TF-IDF + Logistic Regression text classifier to detect
stress in short journal / chat entries, and saves the pipeline
to model/stress_model.joblib
"""
import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report, accuracy_score

df = pd.read_csv("dataset.csv")
X_train, X_test, y_train, y_test = train_test_split(
    df["text"], df["label"], test_size=0.2, random_state=42, stratify=df["label"]
)

pipeline = Pipeline([
    ("tfidf", TfidfVectorizer(
        ngram_range=(1, 2),
        min_df=1,
        max_df=0.9,
        sublinear_tf=True,
    )),
    ("clf", LogisticRegression(max_iter=1000, C=3.0)),
])

pipeline.fit(X_train, y_train)

preds = pipeline.predict(X_test)
acc = accuracy_score(y_test, preds)
print(f"Test accuracy: {acc:.2%}\n")
print(classification_report(y_test, preds, target_names=["Not stressed", "Stressed"]))

joblib.dump(pipeline, "model/stress_model.joblib")
print("\nSaved model to model/stress_model.joblib")
