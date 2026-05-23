"""Training script for the spam detection model.

This script performs the full offline training pipeline:

1. Load spam and ham datasets from ``datasets/``.
2. Vectorize all texts with ``TfidfVectorizer``.
3. Split the data into train/test sets (80/20).
4. Train a ``MultinomialNB`` classifier.
5. Persist the model and vectorizer to ``spam_model.joblib`` and
   ``vectorizer.joblib``.
6. Print evaluation metrics on the held-out test set.

Label convention: ``1`` = spam, ``0`` = ham.

Run from the project root::

        python src/model_exec.py
"""

import json

import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
)
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB

SPAM_DATASET_PATH = "datasets/spam-words.json"
HAM_DATASET_PATH = "datasets/ham-words.json"
MODEL_OUTPUT_PATH = "spam_model.joblib"
VECTORIZER_OUTPUT_PATH = "vectorizer.joblib"
TEST_SIZE = 0.2
RANDOM_STATE = 42


def main() -> None:
    """Train the classifier, save artifacts, and print evaluation metrics."""
    with open(SPAM_DATASET_PATH, encoding="utf-8") as spam_file:
        spam_texts = json.load(spam_file)["spamWord"]

    with open(HAM_DATASET_PATH, encoding="utf-8") as ham_file:
        ham_texts = json.load(ham_file)["hamWord"]

    texts = spam_texts + ham_texts
    labels = [1] * len(spam_texts) + [0] * len(ham_texts)

    vectorizer = TfidfVectorizer()
    features = vectorizer.fit_transform(texts)

    X_train, X_test, y_train, y_test = train_test_split(
        features,
        labels,
        test_size=TEST_SIZE,
        random_state=RANDOM_STATE,
    )

    model = MultinomialNB()
    model.fit(X_train, y_train)

    joblib.dump(model, MODEL_OUTPUT_PATH)
    joblib.dump(vectorizer, VECTORIZER_OUTPUT_PATH)

    y_pred = model.predict(X_test)

    print("F1 Score:", f1_score(y_test, y_pred))
    print("Accuracy:", accuracy_score(y_test, y_pred))
    print("Precision:", precision_score(y_test, y_pred))
    print("Recall:", recall_score(y_test, y_pred))
    print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))


if __name__ == "__main__":
    main()
