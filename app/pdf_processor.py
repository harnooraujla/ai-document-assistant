
# Import required libraries
import pymupdf
from pathlib import Path


def extract_text_from_pdf(pdf_path):
    """Extract text from a PDF while preserving page numbers."""

    # Check whether the supplied path points to an existing file
    if not Path(pdf_path).is_file():
        raise FileNotFoundError(f"PDF file not found: {pdf_path}")

    # Open the PDF and automatically close it when finished
    with pymupdf.open(pdf_path) as document:

        # Create an empty list to store extracted pages
        pages = []

        # Loop through every page while tracking its page number
        for page_num, page in enumerate(document, start=1):

            # Extract readable text from the current page
            text = page.get_text()

            # Store the page number and extracted text
            pages.append({
                "page": page_num,
                "text": text
            })

    return pages
