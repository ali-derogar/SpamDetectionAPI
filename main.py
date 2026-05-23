"""FastAPI application entry point for the spam detection service.

This module exposes a single REST endpoint that accepts a text message and
returns a spam classification together with a confidence score.

Example:
    Run the development server::

        uvicorn main:app --reload

    Or execute this module directly::

        python main.py
"""

from fastapi import FastAPI
from pydantic import BaseModel, Field
import uvicorn

from src.model import check_spam

app = FastAPI(
    title="Spam Detection API",
    description="Classifies English text messages as spam or ham (non-spam).",
    version="1.0.0",
)


class Request(BaseModel):
    """Incoming prediction request body."""

    text: str = Field(
        ...,
        description="The message text to classify.",
        examples=["Hi, meeting tomorrow at 10 AM"],
    )


class Response(BaseModel):
    """Prediction response returned by the API."""

    is_spam: bool = Field(
        ...,
        description="True when the message is classified as spam.",
    )
    probability: float = Field(
        ...,
        description="Estimated spam probability as a percentage (0-100).",
        ge=0,
        le=100,
    )


@app.post("/predict", response_model=Response)
def predict(body: Request) -> Response:
    """Classify a text message and return the spam verdict and probability.

    Args:
        body: Request payload containing the message text.

    Returns:
        Response with ``is_spam`` and ``probability`` fields. The probability
        is rounded to two decimal places.
    """
    is_spam, probability = check_spam(body.text)
    return Response(is_spam=is_spam, probability=round(probability, 2))


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
