from PIL import Image
import pytesseract
import re

# If Tesseract is not in PATH, set it explicitly
# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def run_ocr(file):
    image = Image.open(file.file)  # Uploaded file
    text = pytesseract.image_to_string(image)

    return text

# Regex extraction functions
def extract_pan(text):
    pattern = r'[A-Z]{5}[0-9]{4}[A-Z]'
    match = re.search(pattern, text)
    return match.group() if match else None

def extract_gstin(text):
    pattern = r'\d{2}[A-Z]{5}\d{4}[A-Z]{1}[A-Z\d]{1}[Z]{1}[A-Z\d]{1}'
    match = re.search(pattern, text)
    return match.group() if match else None

def extract_names(text):
    # Dummy example, real extraction requires NLP
    return ["John Doe"] if "John" in text else []

def extract_address(text):
    # Dummy example, real extraction requires NLP
    return []
