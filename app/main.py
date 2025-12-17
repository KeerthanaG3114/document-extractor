from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
import os
from src.pipeline import run_pipeline

app = FastAPI(title="Document Extractor", version="0.1.0")

class ExtractedDocument(BaseModel):
    name: str
    father_name: str
    pan_number: str
    date_of_birth: str
    address: str
    gst_number: str
    tax_department: str
    registration_type: str

@app.get("/")
def root():
    return "Document Extractor API running!"

@app.post("/extract", response_model=ExtractedDocument)
async def extract(file: UploadFile = File(...)):
    # Save uploaded file temporarily
    temp_path = f"temp_{file.filename}"
    with open(temp_path, "wb") as f:
        f.write(await file.read())

    # Run pipeline
    result = run_pipeline(temp_path)

    # Remove temp file
    os.remove(temp_path)
    return result
