from pypdf import PdfReader

def read_pdf(file_path):
    """
    Extract text from a PDF file.
    
    Args:
        file_path: Path to the PDF file
    
    Returns:
        str: Extracted text from all pages
    """
    
    try:
        reader = PdfReader(file_path)
        
        text = ""
        
        for page in reader.pages:
            extracted = page.extract_text()
            
            if extracted:
                text += extracted + "\n"
        
        return text.strip()
    
    except Exception as e:
        raise Exception(f"Error reading PDF: {str(e)}")