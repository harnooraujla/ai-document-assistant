
print("TEST SCRIPT STARTED!")
# Import our function from pdf_processor.py
from app.pdf_processor import extract_text_from_pdf

# Specify the location of our sample PDF
pdf_path = "sample_documents/sample.pdf"

# Call our function and store the extracted results
extracted_pages = extract_text_from_pdf(pdf_path)

# Display the results
print(extracted_pages)
