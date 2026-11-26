#Import required libraries 
import pymupdf #imports the PyMuPDF librry so python can work with PDF files

#Generate function to extract PDF accepting only one input (pdf_path)
def extract_text_from_pdf(pdf_path):
    """Extract text from a PDF while preserving page numbers.""" #docstring

    document = pymupdf.open(pdf_path) #open PDF and stores resulting document object in document variable 


    pages = [] #generate empty list to store text from every page 

    #Initiate loop going thorugh each page | enumerate allows for keeping track of index and value 
    for page_num, page in enumerate(document, start=1): #start at page 1
        text = page.get_text() #extract readable text from current page 

        pages.append({ #Save results, adding dictionary to our list for each page to preserve page references 
            "page": page_num, 
            "text": text
        })

    document.close()

    return pages