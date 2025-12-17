import sys
sys.path.append("src")  # Make src folder visible to Python

from extractor.ner_extractor import extract_entities

ocr_text = """
This is to certify that RAHUL SHARMA, residing at 123 MG Road, Bengaluru, has PAN ABCDE1234F 
and GSTIN 29ABCDE1234F1Z5.
"""

entities = extract_entities(ocr_text)
print("Name(s):", entities.get("PERSON"))
print("Address(es):", entities.get("GPE"))
