from PIL import Image
import pytesseract

# Set Tesseract path (you already installed it correctly)
pytesseract.pytesseract.tesseract_cmd = r"C:\Users\KEERTHANA G\AppData\Local\Programs\Tesseract-OCR\tesseract.exe"

image_path = "temp.jpg"   # your image file

text = pytesseract.image_to_string(Image.open(image_path))

print("========== OCR OUTPUT ==========")
print(text)
