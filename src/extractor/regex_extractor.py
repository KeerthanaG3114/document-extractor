import re

PAN_REGEX = r"[A-Z]{5}[0-9]{4}[A-Z]"
GST_REGEX = r"\d{2}[A-Z]{5}[0-9]{4}[A-Z][1-9A-Z]Z[0-9A-Z]"

def extract_pan(text):
    match = re.search(PAN_REGEX, text)
    return match.group() if match else None

def extract_gstin(text):
    match = re.search(GST_REGEX, text)
    return match.group() if match else None
