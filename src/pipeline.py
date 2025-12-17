from src.ocr.reader import read_image
from src.extractors.pan import extract_pan_fields

def run_pipeline(image_path):
    # 1. OCR
    ocr_text = read_image(image_path)
    
    # 2. Extract structured fields
    final_data = extract_pan_fields(ocr_text)
    return final_data

# CLI test
if __name__ == "__main__":
    import sys
    path = sys.argv[1] if len(sys.argv) > 1 else "Pancard.jpg"
    result = run_pipeline(path)
    print("--- FINAL EXTRACTED DATA ---")
    print(result)
