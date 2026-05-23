from fastapi import FastAPI
from pydantic import BaseModel

from model import check_spam

app = FastAPI(title="Spam Detection API")


class Request(BaseModel):
    text: str


class Response(BaseModel):
    is_spam: bool
    probability: float  # spam probability as percent (0-100)


@app.post("/predict", response_model=Response)
def predict(body: Request):
    is_spam, probability = check_spam(body.text)
    return Response(is_spam=is_spam, probability=round(probability, 2))
