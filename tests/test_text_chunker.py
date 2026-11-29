#Import Library from python for automatic testing 
import unittest

from app.text_chunker import split, chunk_pages

#Child class inheriting from TestCase
class TestTextChunker(unittest.TestCase):

    #Method defines individual test 
    def test_split_text_into_chunks(self):
        text = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

        result = split(text, size=10, overlap=2) #calling split(text, size, overlap) function 

        expected = [
            "ABCDEFGHIJ",
            "IJKLMNOPQR",
            "QRSTUVWXYZ"
        ]

        self.assertEqual(result, expected) #method compares output results with expected 

    #Method tests how the function handles empty input,
    def test_empty_text(self):
        result = split("", size=10, overlap=2) #passes empty string into function making while immediately false 
        #function should return empy list, .assertEqual() will verify 
        self.assertEqual(result, [])

    #Method tests how function handles invalid chunk sizes (0 or less)
    def test_invalid_chunk_size(self):
        with self.assertRaises(ValueError): #assertRaises() checks whether particular error occurs 
            split("Hello World", size=0, overlap=0) #size = 0, which is invalid 

    #Method tests to ensure negative overlap values are rejected
    def test_negative_overlap(self):
        #Expect ValueError when overlap is negative
        with self.assertRaises(ValueError):
            split("Hello World", size=10, overlap=-1)


    #Method tests to ensure overlap cannot equal chunk size
    def test_overlap_equal_to_chunk_size(self):
        #Expect ValueError when overlap equals the chunk size
        with self.assertRaises(ValueError):
            split("Hello World", size=10, overlap=10)

    # Test that chunks retain their original PDF page numbers
    def test_chunk_pages_preserves_page_numbers(self):

        # Create sample extracted PDF pages
        pages = [
            {"page": 1, "text": "ABCDEFGHIJ"},
            {"page": 2, "text": "KLMNOPQRST"}
        ]

        # Split each page into chunks
        result = chunk_pages(pages, size=5, overlap=1)

        # Define the expected chunks and their page numbers
        expected = [
            {"page": 1, "text": "ABCDE"},
            {"page": 1, "text": "EFGHI"},
            {"page": 1, "text": "IJ"},
            {"page": 2, "text": "KLMNO"},
            {"page": 2, "text": "OPQRS"},
            {"page": 2, "text": "ST"}
        ]

        # Compare actual results with expected results
        self.assertEqual(result, expected)

    
    # Test text shorter than the requested chunk size
    def test_text_shorter_than_chunk_size(self):
        result = split("HELLO", size=10, overlap=2)

        expected = ["HELLO"]

        self.assertEqual(result, expected)

    # Test text exactly equal to the requested chunk size
    def test_text_equal_to_chunk_size(self):
        result = split("ABCDEFGHIJ", size=10, overlap=2)

        expected = ["ABCDEFGHIJ"]

        self.assertEqual(result, expected)

    # Test splitting text without any overlap
    def test_zero_overlap(self):
        result = split("ABCDEFGHIJKLMNO", size=5, overlap=0)

        expected = [
            "ABCDE",
            "FGHIJ",
            "KLMNO"
        ]

        self.assertEqual(result, expected)

    # Test chunk_pages with an empty list of pages
    def test_empty_pages(self):
        result = chunk_pages([], size=10, overlap=2)

        self.assertEqual(result, [])



if __name__ == "__main__":
    unittest.main() #discovers the test methods in our class, executes them, and reports whether they passed or failed
