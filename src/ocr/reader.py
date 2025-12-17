import easyocr

reader = easyocr.Reader(['en'], gpu=False)

def read_image(image_path):
    """Return text extracted from image"""
    result = reader.readtext(image_path, detail=1)
    extracted_text = [text for bbox, text, conf in result]
    return extracted_text
