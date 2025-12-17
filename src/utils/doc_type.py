def detect_document_type(texts):
    full = " ".join(texts).upper()

    if "PERMANENT ACCOUNT NUMBER" in full:
        return "PAN"
    if "GSTIN" in full:
        return "GST"

    return "UNKNOWN"
