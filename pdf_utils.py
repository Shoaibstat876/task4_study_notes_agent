from pypdf import PdfReader

def extract_text_from_pdf(pdf_file):
    """
    Extracts all text from a PDF file and returns it as a single string.
    """
    try:
        reader = PdfReader(pdf_file)
        text = ""

        for page in reader.pages:
            text += page.extract_text() + "\n"

        return text.strip()

    except Exception as e:
        return f"Error reading PDF: {str(e)}"
