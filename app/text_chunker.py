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