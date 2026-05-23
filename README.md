# Spam Detection API

## Run

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

Docs: http://127.0.0.1:8000/docs

## API

`POST /predict`

Request:

```json
{ "text": "Congratulations! You won $1000" }
```

Response:

```json
{ "is_spam": true, "probability": 95.5 }
```

`probability` is the spam likelihood in percent (0-100).

## Your ML task

Implement `check_spam()` in `model.py` after you train and serialize your model.
