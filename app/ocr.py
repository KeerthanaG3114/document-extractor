import pytesseract
import cv2
from pdf2image import convert_from_bytes
import numpy as np

def extract_text_from_image(image_bytes):
    image = cv2.imdecode(
        np.frombuffer(image_bytes, np.uint8),
        cv2.IMREAD_COLOR
    )
    text = pytesseract.image_to_string(image)
    return text

def extract_text_from_pdf(pdf_bytes):
    images = convert_from_bytes(pdf_bytes)
    text = ""
    for img in images:
        text += pytesseract.image_to_string(img)
    return text
