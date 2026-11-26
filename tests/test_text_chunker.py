#Import Library from python for automatic testing 
import unittest

from app.text_chunker import split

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


if __name__ == "__main__":
    unittest.main() #discovers the test methods in our class, executes them, and reports whether they passed or failed
