def regex_confidence(match_found: bool) -> float:
    return 0.95 if match_found else 0.0


def ocr_confidence(text: str) -> float:
    if not text:
        return 0.0
    length = len(text.strip())
    return min(0.5 + (length / 100), 0.9)
