# Spam Detection API

English text spam classification API built with **FastAPI** and **Scikit-learn**.  
Accepts a message and returns whether it is spam (`is_spam`) and the spam probability as a percentage (`probability`).

---

## Features

- Simple REST API with FastAPI
- **Multinomial Naive Bayes** + **TF-IDF** classifier
- English dataset: 1000 spam samples + 1000 ham (non-spam) samples
- Probabilistic output (0–100%) instead of a hard yes/no only
- Swagger UI for interactive testing

---

## Project Structure

```
SpamDetectionAPI/
├── main.py                 # FastAPI entry point
├── src/
│   ├── model.py            # check_spam() — main inference interface
│   ├── model_helper.py     # Model loading and predict_proba
│   └── model_exec.py       # Training script
├── datasets/
│   ├── spam-words.json     # 1000 spam phrases
│   └── ham-words.json      # 1000 legitimate phrases
├── spam_model.joblib       # Trained model (generated after training)
├── vectorizer.joblib       # TF-IDF vectorizer (generated after training)
└── requirements.txt
```

---

## Requirements

- Python 3.10+
- pip

---

## Installation

```bash
git clone <repo-url>
cd SpamDetectionAPI

python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

pip install -r requirements.txt
```

---

## Train the Model

Train the model before running the API (`.joblib` files are listed in `.gitignore`):

```bash
python src/model_exec.py
```

Sample metrics on the held-out test set (20%):

| Metric | Value |
|--------|-------|
| Accuracy | ~95% |
| F1 Score | ~95% |
| Precision | ~95% |
| Recall | ~96% |

Confusion matrix:

```
                 Predicted ham   Predicted spam
Actual ham              190              11
Actual spam               8             191
```

---

## Run the API

```bash
uvicorn main:app --reload
```

Or:

```bash
python main.py
```

- API: http://127.0.0.1:8000
- Swagger: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

---

## API Reference

### `POST /predict`

**Request**

```json
{
  "text": "Act now — claim your free cash prize"
}
```

**Response**

```json
{
  "is_spam": true,
  "probability": 98.6
}
```

| Field | Type | Description |
|-------|------|-------------|
| `is_spam` | `bool` | `true` when spam probability is >= 70% |
| `probability` | `float` | Spam probability from 0 to 100 |

**curl examples**

```bash
curl -X POST http://127.0.0.1:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"text": "Hi, meeting tomorrow at 10 AM"}'
```

```bash
curl -X POST http://127.0.0.1:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"text": "90% discount — click here now"}'
```

---

## How the Model Works

```
Input text
    ↓
TfidfVectorizer  (vectorizer.joblib)
    ↓
MultinomialNB    (spam_model.joblib)
    ↓
predict_proba → spam class probability (label=1)
    ↓
probability × 100  →  is_spam if >= 70
```

**Training labels**

| Class | Label |
|-------|-------|
| Spam | `1` |
| Ham (non-spam) | `0` |

`predict_proba` returns `[P(ham), P(spam)]`. Use index `1` for the spam probability:

```python
proba = model.predict_proba(X)[0]
spam_probability = proba[1]   # not proba[0]
```

---

## Quick Python Test

```python
from src.model import check_spam

is_spam, prob = check_spam("Hi, good morning")
print(is_spam, prob)   # False, ~1.3

is_spam, prob = check_spam("Claim your free cash prize now")
print(is_spam, prob)   # True, ~98.9
```

---

## Limitations

- The dataset is based on **short phrases**, not full messages — accuracy may drop on long real-world text.
- The model is trained on **English** samples only.
- The 70% threshold in `src/model.py` is fixed and configurable.
- TF-IDF + Naive Bayes is lightweight; production use may require a larger dataset and a stronger model.

---

## Key Dependencies

| Package | Purpose |
|---------|---------|
| FastAPI | REST API |
| Uvicorn | ASGI server |
| scikit-learn | TF-IDF + Naive Bayes |
| joblib | Model serialization |

---

## Development

1. Extend datasets in `datasets/`.
2. Re-run `python src/model_exec.py`.
3. Restart the API (the model is lazy-loaded on the first request).

To change the classification threshold, edit `SPAM_THRESHOLD_PERCENT` in `src/model.py`.

To regenerate the English datasets:

```bash
python scripts/generate_datasets.py
```
