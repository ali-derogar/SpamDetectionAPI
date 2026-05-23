"""Public inference interface for spam classification.

This module provides the ``check_spam`` function used by the FastAPI layer.
It converts raw model probabilities into a boolean decision and a percentage
score suitable for API responses.
"""

from .model_helper import predict

# Minimum spam probability (percent) required to mark a message as spam.
SPAM_THRESHOLD_PERCENT = 70


def check_spam(text: str) -> tuple[bool, float]:
    """Classify a message as spam or ham.

    The underlying classifier outputs a probability in the range [0.0, 1.0].
    This function scales that value to a percentage and applies a fixed
    decision threshold.

    Args:
        text: Input message to classify. Empty strings are allowed but may
            produce unreliable predictions.

    Returns:
        A tuple ``(is_spam, probability)`` where:

        - ``is_spam`` is ``True`` when the spam probability is greater than
          or equal to :data:`SPAM_THRESHOLD_PERCENT`.
        - ``probability`` is the estimated spam likelihood as a percentage
          in the range 0-100.

    Example:
        >>> is_spam, probability = check_spam("Claim your free cash prize")
        >>> isinstance(is_spam, bool)
        True
        >>> 0 <= probability <= 100
        True
    """
    probability_percent = predict(text) * 100
    return probability_percent >= SPAM_THRESHOLD_PERCENT, probability_percent
