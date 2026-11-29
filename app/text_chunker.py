# Function used to split text in PDF into smaller chunks using character-based implementation
def split(text, size=500, overlap=50):
    """Split text into overlapping chunks."""

    # Validate chunk size
    if size <= 0:
        raise ValueError("Chunk size must be greater than 0.")

    # Validate overlap
    if overlap < 0 or overlap >= size:
        raise ValueError("Overlap must be non-negative and smaller than chunk size.")

    # Generate chunks list to store results
    chunks = []

    start = 0  # Start at the very first character

    while start < len(text):  # Keep looping until we reach the end of the text
        end = start + size

        # Extract a portion of the string using slicing.
        # Start position is included; end position is excluded.
        chunk = text[start:end]

        chunks.append(chunk)  # Add the chunk to our list
        
        # Stop if we have reached the end of the text
        if end >= len(text):
            break

        start += size - overlap

    return chunks

def chunk_pages(pages, size=500, overlap=50):
    """Split extracted PDF pages into chunks while preserving page numbers."""

    # Create an empty list to store all chunks
    all_chunks = []

    # Loop through each page in the extracted PDF
    for page in pages:

        # Retrieve the page number from the dictionary
        page_number = page["page"]

        # Retrieve the text from the dictionary
        page_text = page["text"]

        # Split the page text into smaller chunks
        page_chunks = split(page_text, size, overlap)

        # Loop through each chunk generated from the page
        for chunk in page_chunks:

            # Store the chunk together with its original page number
            all_chunks.append({
                "page": page_number,
                "text": chunk
            })

    return all_chunks