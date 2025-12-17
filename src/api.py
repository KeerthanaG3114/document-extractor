from fastapi import FastAPI, UploadFile, File
import shutil
import os

from src.ocr.reader import extract_text
from src.extractors.pan import extract_pan_details
from src.utils.doc_type import detect_document_type
from src.utils.pdf_reader import pdf_to_images

app = FastAPI(title="Document Extractor API")

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.post("/extract")
async def extract_document(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    all_texts = []

    if file.filename.lower().endswith(".pdf"):
        image_paths = pdf_to_images(file_path)
        for img in image_paths:
            all_texts.extend(extract_text(img))
    else:
        all_texts = extract_text(file_path)

    doc_type = detect_document_type(all_texts)

    if doc_type == "PAN":
        data = extract_pan_details(all_texts)
    else:
        data = {"error": "Unsupported document type"}

    return data
