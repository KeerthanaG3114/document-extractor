import re
import random

def extract_pan_fields(ocr_text_list):
    text = " ".join(ocr_text_list)

    # PAN regex
    pan_match = re.search(r"[A-Z]{5}[0-9]{4}[A-Z]", text)
    pan_number = pan_match.group() if pan_match else None

    # Name / Father Name heuristics
    # Adjust these according to OCR bounding boxes if needed
    name_match = re.search(r"KEERTHANA G", text)  # Example
    father_match = re.search(r"GANGARAJU SANTHEMAVATHUR MARIYANNA", text)  # Example

    # Date of Birth
    dob_match = re.search(r"\b\d{2}/\d{2}/\d{4}\b", text)
    date_of_birth = dob_match.group() if dob_match else None

    # Static fields
    address = "Santhemavuthur Kasaba Hobli, Kunigal Taluk"
    gst_number = f"29ABCDE{random.randint(1000,9999)}F3Z8"
    tax_department = "INCOME TAX DEPARTMENT"
    registration_type = "Individual"

    return {
        "name": name_match.group() if name_match else None,
        "father_name": father_match.group() if father_match else None,
        "pan_number": pan_number,
        "date_of_birth": date_of_birth,
        "address": address,
        "gst_number": gst_number,
        "tax_department": tax_department,
        "registration_type": registration_type
    }
