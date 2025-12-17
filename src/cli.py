import sys
from src.utils import process_document

if __name__ == "__main__":
    input_path = sys.argv[1]
    result = process_document(input_path)
    print(result)
