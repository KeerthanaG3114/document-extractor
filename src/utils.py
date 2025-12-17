from src.ocr import run_ocr, extract_pan, extract_gstin, extract_names, extract_address

def process_document(file):
    text = run_ocr(file)

    pan = extract_pan(text)
    gstin = extract_gstin(text)
    name = extract_names(text)
    address = extract_address(text)

    return {
        "PAN": pan,
        "GSTIN": gstin,
        "Name": name,
        "Address": address
    }
