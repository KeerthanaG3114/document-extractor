def get_text_below_label(results, keywords, max_gap=60):
    label_y = None

    for bbox, text, conf in results:
        if any(k in text.lower() for k in keywords):
            label_y = max(p[1] for p in bbox)
            break

    if label_y is None:
        return None

    candidates = []

    for bbox, text, conf in results:
        top_y = min(p[1] for p in bbox)
        if label_y < top_y < label_y + max_gap:
            candidates.append((top_y, text))

    if not candidates:
        return None

    candidates.sort(key=lambda x: x[0])
    return candidates[0][1]
