import re

def extract_gst_details(texts):
    gst_data = {
        "gstin": None,
        "business_name": None,
        "registration_date": None
    }

    for t in texts:
        t_upper = t.upper()

        if re.match(r"\d{2}[A-Z]{5}\d{4}[A-Z]{1}[1-9A-Z]{1}Z[0-9A-Z]{1}", t_upper):
            gst_data["gstin"] = t_upper

        if "LEGAL NAME" in t_upper:
            idx = texts.index(t)
            if idx + 1 < len(texts):
                gst_data["business_name"] = texts[idx + 1]

        if "REGISTRATION DATE" in t_upper:
            idx = texts.index(t)
            if idx + 1 < len(texts):
                gst_data["registration_date"] = texts[idx + 1]

    return gst_data
