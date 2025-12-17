from utils import process_document

def test_pan_document():
    file_path = "data/samples/pan_1.jpg"
    result = process_document(file_path)
    assert "PAN" in result and result["PAN"]["value"] == "ABCDE1234F"
    assert "Name" in result and len(result["Name"]) > 0
    print("PAN test passed!")

def test_gst_document():
    file_path = "data/samples/gst_1.pdf"
    result = process_document(file_path)
    assert "GSTIN" in result and result["GSTIN"]["value"] == "29ABCDE1234F1Z5"
    assert "Address" in result and len(result["Address"]) > 0
    print("GST test passed!")

if __name__ == "__main__":
    test_pan_document()
    test_gst_document()
