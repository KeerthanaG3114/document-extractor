def confidence_score(value):
    return 0.95 if value else 0.0


def assign_confidence(extracted_data):
    scored_data = {}
    for key, value in extracted_data.items():
        if isinstance(value, list):
            scored_data[key] = [{"value": v, "confidence": confidence_score(v)} for v in value]
        else:
            scored_data[key] = {"value": value, "confidence": confidence_score(value)}
    return scored_data
