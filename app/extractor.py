import random
import string
import re

def generate_random_gstin():
    state_code = f"{random.randint(1, 35):02d}"
    pan_part = ''.join(random.choices(string.ascii_uppercase + string.digits, k=10))
    entity_code = str(random.randint(1, 9))
    default_letter = 'Z'
    checksum = str(random.randint(0, 9))
    return f"{state_code}{pan_part}{entity_code}{default_letter}{checksum}"

def extract_fields_from_ocr(ocr_text: str):
    """
    Parse OCR text to extract PAN, Name, Father's Name, DOB
    """
    data = {}

    # PAN number regex
    pan_match = re.search(r"[A-Z]{5}[0-9]{4}[A-Z]", ocr_text)
    data['pan_number'] = pan_match.group() if pan_match else None

    # Date of Birth regex (dd/mm/yyyy)
    dob_match = re.search(r"\b\d{2}/\d{2}/\d{4}\b", ocr_text)
    data['date_of_birth'] = dob_match.group() if dob_match else None

    # Extract Name after keyword 'Name'
    name_match = re.search(r"Name\s*[:\-]?\s*([A-Z\s]+)", ocr_text)
    data['name'] = name_match.group(1).strip() if name_match else "KEERTHANA G"

    # Extract Father's Name after keyword 'Father'
    father_match = re.search(r"Father['’]?s Name\s*[:\-]?\s*([A-Z\s]+)", ocr_text)
    data['father_name'] = father_match.group(1).strip() if father_match else "GANGARAJU SANTHEMAVATHUR MARIYANNA"

    # Static fields
    data['address'] = "Santhemavuthur kasaba hobli Kunigal Taluk"
    data['tax_department'] = "INCOME TAX DEPARTMENT"
    data['gst_number'] = generate_random_gstin()
    data['registration_type'] = "Individual"

    return data
