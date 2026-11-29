# Import library for automated testing
import unittest
import pymupdf

# Import our project functions
from app.pdf_processor import extract_text_from_pdf
from app.text_chunker import chunk_pages


# Create test class
class TestPDFExtraction(unittest.TestCase):

    # Test that PDF text is extracted correctly
    def test_extract_text_from_pdf(self):

        # Specify the location of our sample PDF
        pdf_path = "sample_documents/sample.pdf"

        # Extract text from the PDF
        extracted_pages = extract_text_from_pdf(pdf_path)

        # Verify that the PDF contains two extracted pages
        self.assertEqual(len(extracted_pages), 2)

        # Verify that the first page has the correct page number
        self.assertEqual(extracted_pages[0]["page"], 1)

        # Verify that the second page has the correct page number
        self.assertEqual(extracted_pages[1]["page"], 2)

        # Verify that the expected text was extracted
        self.assertIn("Artificial intelligence", extracted_pages[0]["text"])
        self.assertIn("Machine learning", extracted_pages[1]["text"])

    
    # Test that extracted PDF text can be converted into chunks - integration test
    def test_pdf_to_chunks_preserves_page_numbers(self):

        # Specify the location of our sample PDF
        pdf_path = "sample_documents/sample.pdf"

        # Extract text from the PDF
        extracted_pages = extract_text_from_pdf(pdf_path)

        # Convert the extracted pages into smaller chunks
        chunks = chunk_pages(extracted_pages, size=50, overlap=10)

        # Verify that chunks were successfully generated
        self.assertTrue(chunks)

        # Verify that the first three chunks belong to page 1
        self.assertEqual(chunks[0]["page"], 1)
        self.assertEqual(chunks[1]["page"], 1)
        self.assertEqual(chunks[2]["page"], 1)

        # Verify that the remaining three chunks belong to page 2
        self.assertEqual(chunks[3]["page"], 2)
        self.assertEqual(chunks[4]["page"], 2)
        self.assertEqual(chunks[5]["page"], 2)

    
    # Test that attempting to open a missing PDF raises an error
    def test_missing_pdf_file(self):

        # Specify a PDF path that does not exist
        pdf_path = "sample_documents/does_not_exist.pdf"

        # Verify that opening the missing PDF raises FileNotFoundError
        with self.assertRaises(FileNotFoundError):
            extract_text_from_pdf(pdf_path)

    
  
    # Test that an invalid PDF file raises the expected error
    def test_invalid_pdf_file(self):

        # Specify the location of our invalid PDF
        pdf_path = "sample_documents/invalid.pdf"

        # Create a file containing text instead of valid PDF data
        with open(pdf_path, "w") as file:
            file.write("This is not a valid PDF file.")

        # Verify that PyMuPDF raises its specific invalid-file exception
        with self.assertRaises(pymupdf.FileDataError):
            extract_text_from_pdf(pdf_path)


    
    # Test that a valid PDF with no text is extracted correctly
    def test_blank_pdf(self):

        # Specify the location of our blank PDF
        pdf_path = "sample_documents/blank.pdf"

        # Extract the PDF contents
        extracted_pages = extract_text_from_pdf(pdf_path)

        # Verify that the PDF contains exactly one page
        self.assertEqual(len(extracted_pages), 1)

        # Verify that the page number is preserved
        self.assertEqual(extracted_pages[0]["page"], 1)

        # Verify that the extracted text is empty, strip removes white spaces 
        self.assertEqual(extracted_pages[0]["text"].strip(), "")







if __name__ == "__main__":
    unittest.main()