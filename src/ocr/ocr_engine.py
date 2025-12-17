# src/ocr/ocr_engine.py
import pytesseract
from PIL import Image

def run_ocr(image_path: str) -> str:
    """Extract text from an image file using Tesseract OCR"""
    img = Image.open(image_path)
    text = pytesseract.image_to_string(img)
    return text
