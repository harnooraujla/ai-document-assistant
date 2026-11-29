
# Import library
import pymupdf

# Create a new empty PDF
document = pymupdf.open() #generates new document object 

# Create page 1 and add some text
page1 = document.new_page() #method part of object document
page1.insert_text(
    (72, 72),
    "Page 1: Artificial intelligence allows computers to perform tasks that normally require human intelligence."
)

# Create page 2 and add some text
page2 = document.new_page() #function new page 
page2.insert_text(
    (72, 72),
    "Page 2: Machine learning is a branch of artificial intelligence that learns patterns from data."
)

# Save the PDF inside sample_documents
document.save("sample_documents/sample.pdf")

# Close the PDF
document.close()

print("Sample PDF created successfully!")


# Create a blank PDF for testing
blank_document = pymupdf.open()

# Create one empty page
blank_document.new_page()

# Save the blank PDF
blank_document.save("sample_documents/blank.pdf")

# Close the document
blank_document.close()

print("Blank PDF created successfully!")

