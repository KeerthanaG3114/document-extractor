import re

PAN_REGEX = r"[A-Z]{5}[0-9]{4}[A-Z]"
GST_REGEX = r"\d{2}[A-Z]{5}\d{4}[A-Z]{1}[A-Z\d]{1}Z[A-Z\d]"

def find_pan(text):
    match = re.search(PAN_REGEX, text)
    return match.group() if match else None

def find_gst(text):
    match = re.search(GST_REGEX, text)
    return match.group() if match else None
