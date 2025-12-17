from src.extractors.pan import extract_pan

sample_text = [
    "INCOME TAX DEPARTMENT",
    "NBVPK7621C",
    "Name",
    "KEERTHANA G"
]

print(extract_pan(sample_text))
