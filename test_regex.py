import re

ocr_text = """
STL fara
INCOME TAX DEPARTMENT

Permanent Account Number Card

~ y | NBVPK7621C

ara Name
KEERTHANA G ,

fraser aH Father's Name
GANGARAJU SANTHEMAVATHUR

Date of Birth
03/11/2004
"""

# PAN regex
pan_match = re.search(r"\b[A-Z]{5}[0-9]{4}[A-Z]\b", ocr_text)

# Date regex
dob_match = re.search(r"\b\d{2}/\d{2}/\d{4}\b", ocr_text)

# Name (simple heuristic)
name_match = re.search(r"\n([A-Z ]{3,})\s*,", ocr_text)

result = {
    "PAN": pan_match.group() if pan_match else None,
    "Name": name_match.group(1).strip() if name_match else None,
    "DOB": dob_match.group() if dob_match else None
}

print("========== EXTRACTED FIELDS ==========")
print(result)
