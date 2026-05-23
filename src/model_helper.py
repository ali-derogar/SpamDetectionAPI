"""Model loading and low-level prediction utilities.

This module lazily loads the serialized scikit-learn classifier and TF-IDF
vectorizer from disk and exposes a single ``predict`` function that returns
the spam class probability for a given text input.

Training labels follow this convention:

    - ``0`` -> ham (non-spam)
    - ``1`` -> spam

Therefore ``predict_proba`` index ``1`` corresponds to the spam probability.
"""

from __future__ import annotations

import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

MODEL_PATH = "spam_model.joblib"
VECTORIZER_PATH = "vectorizer.joblib"

# Cached artifacts loaded on first prediction request.
model: MultinomialNB | None = None
vectorizer: TfidfVectorizer | None = None


def load_model() -> tuple[MultinomialNB, TfidfVectorizer]:
    """Load the trained classifier and vectorizer from disk.

    Returns:
        A tuple ``(model, vectorizer)`` containing the deserialized
        scikit-learn objects saved by ``model_exec.py``.

    Raises:
        FileNotFoundError: If either artifact file is missing. Run
            ``python src/model_exec.py`` to generate them first.
    """
    loaded_model = joblib.load(MODEL_PATH)
    loaded_vectorizer = joblib.load(VECTORIZER_PATH)
    return loaded_model, loaded_vectorizer


def predict(text: str) -> float:
    """Return the estimated spam probability for a single text input.

    The model and vectorizer are loaded lazily on the first call and reused
    for subsequent requests.

    Args:
        text: Message to score.

    Returns:
        Spam probability as a float in the range [0.0, 1.0], where ``1.0``
        means the model is fully confident the message is spam.

    Note:
        This function returns ``predict_proba[..., 1]``, i.e. the probability
        of class ``1`` (spam). Do not use index ``0``, which represents ham.
    """
    global model, vectorizer

    if model is None or vectorizer is None:
        model, vectorizer = load_model()

    text_vectorized = vectorizer.transform([text])
    probabilities = model.predict_proba(text_vectorized)
    return float(probabilities[0][1])
