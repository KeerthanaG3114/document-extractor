import re
from src.utils.confidence import regex_confidence


PAN_REGEX = r"[A-Z]{5}[0-9]{4}[A-Z]"
GSTIN_REGEX = r"\d{2}[A-Z]{5}\d{4}[A-Z][A-Z0-9]Z[A-Z0-9]"


def extract_pan(text: str):
    match = re.search(PAN_REGEX, text)
    return {
        "value": match.group() if match else None,
        "confidence": regex_confidence(bool(match))
    }


def extract_gstin(text: str):
    match = re.search(GSTIN_REGEX, text)
    return {
        "value": match.group() if match else None,
        "confidence": regex_confidence(bool(match))
    }
